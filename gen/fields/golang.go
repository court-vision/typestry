// Which fields of the registry's messages a Go module reads, and which it fills in, as Go's own type checker sees it.
// uses.py runs it in the module: `go run golang.go <the registry's module>` prints, for each package here, each of the
// registry's packages it uses and each struct there, the fields that are "read" and "sent", by their names in JSON.
//
// What encoding/json fills in or writes out isn't a use: only code that names a field is.
package main

import (
	"encoding/json"
	"fmt"
	"go/ast"
	"go/importer"
	"go/parser"
	"go/token"
	"go/types"
	"io"
	"os"
	"os/exec"
	"path/filepath"
	"reflect"
	"slices"
	"strings"
)

// uses is, by package here, by package there, by struct, by "read" or "sent": the fields.
type uses map[string]map[string]map[string]map[string][]string

func main() {
	found, err := look(os.Args[1])
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	json.NewEncoder(os.Stdout).Encode(found)
}

func look(registry string) (uses, error) {
	list := exec.Command("go", "list", "-export", "-deps", "-json=ImportPath,Export,Dir,GoFiles,DepOnly,Imports", "./...")
	list.Stderr = os.Stderr
	out, err := list.Output()
	if err != nil {
		return nil, fmt.Errorf("go list: %w", err)
	}
	type listed struct {
		ImportPath, Export, Dir string
		GoFiles, Imports        []string
		DepOnly                 bool
	}
	exports, here := map[string]string{}, []listed{}
	for from := json.NewDecoder(strings.NewReader(string(out))); from.More(); {
		var p listed
		if err := from.Decode(&p); err != nil {
			return nil, err
		}
		exports[p.ImportPath] = p.Export
		if !p.DepOnly {
			here = append(here, p)
		}
	}
	files := token.NewFileSet()
	compiled := importer.ForCompiler(files, "gc", func(path string) (io.ReadCloser, error) { return os.Open(exports[path]) })
	found := uses{}
	for _, p := range here {
		var syntax []*ast.File
		for _, name := range p.GoFiles {
			file, err := parser.ParseFile(files, filepath.Join(p.Dir, name), nil, parser.SkipObjectResolution)
			if err != nil {
				return nil, err
			}
			syntax = append(syntax, file)
		}
		info := &types.Info{Selections: map[*ast.SelectorExpr]*types.Selection{}, Types: map[ast.Expr]types.TypeAndValue{}}
		if _, err := (&types.Config{Importer: compiled}).Check(p.ImportPath, files, syntax, info); err != nil {
			return nil, err
		}
		note := func(how string, of types.Type, field int) {
			if name, ok := registered(of, registry); ok {
				inside := of.Underlying().(*types.Struct)
				called, _, _ := strings.Cut(reflect.StructTag(inside.Tag(field)).Get("json"), ",")
				found.add(p.ImportPath, name.Pkg().Path(), name.Name(), how, called)
			}
		}
		for _, file := range syntax {
			given := map[ast.Expr][]string{} // what is done to x.F, when that isn't only to read it
			ast.Inspect(file, func(node ast.Node) bool {
				switch n := node.(type) {
				case *ast.AssignStmt:
					for _, left := range n.Lhs {
						given[ast.Unparen(left)] = []string{"sent"}
						if n.Tok != token.ASSIGN { // x.F += v
							given[ast.Unparen(left)] = []string{"read", "sent"}
						}
					}
				case *ast.IncDecStmt:
					given[ast.Unparen(n.X)] = []string{"read", "sent"}
				case *ast.UnaryExpr:
					if n.Op == token.AND { // and whoever has &x.F may do either
						given[ast.Unparen(n.X)] = []string{"read", "sent"}
					}
				case *ast.SelectorExpr:
					if s := info.Selections[n]; s != nil && s.Kind() == types.FieldVal {
						of, hows := s.Recv(), given[n]
						if hows == nil {
							hows = []string{"read"}
						}
						for _, i := range s.Index() { // through what is embedded, to the field itself
							of = plain(of)
							for _, how := range hows {
								note(how, of, i)
							}
							of = of.Underlying().(*types.Struct).Field(i).Type()
						}
					}
				case *ast.CompositeLit:
					of := plain(info.Types[n].Type)
					if inside, ok := of.Underlying().(*types.Struct); ok {
						for i, value := range n.Elts {
							if pair, ok := value.(*ast.KeyValueExpr); ok {
								i = slices.IndexFunc(slices.Collect(inside.Fields()), func(f *types.Var) bool { return f.Name() == pair.Key.(*ast.Ident).Name })
							}
							note("sent", of, i)
						}
					}
				}
				return true
			})
		}
	}
	return found, nil
}

// plain is what a pointer points at, or the type itself.
func plain(t types.Type) types.Type {
	if to, ok := t.Underlying().(*types.Pointer); ok {
		return types.Unalias(to.Elem())
	}
	return types.Unalias(t)
}

// registered is the name of a type that the registry's module has.
func registered(t types.Type, registry string) (*types.TypeName, bool) {
	named, ok := t.(*types.Named)
	if !ok || named.Obj().Pkg() == nil || !strings.HasPrefix(named.Obj().Pkg().Path(), registry+"/") {
		return nil, false
	}
	return named.Obj(), true
}

func (u uses) add(here, there, message, how, field string) {
	if u[here] == nil {
		u[here] = map[string]map[string]map[string][]string{}
	}
	if u[here][there] == nil {
		u[here][there] = map[string]map[string][]string{}
	}
	if u[here][there][message] == nil {
		u[here][there][message] = map[string][]string{}
	}
	if at, seen := slices.BinarySearch(u[here][there][message][how], field); !seen {
		u[here][there][message][how] = slices.Insert(u[here][there][message][how], at, field)
	}
}
