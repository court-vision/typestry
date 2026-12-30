/*
 * Which fields of the registry's types a page's code reads, which it fills in and which routes it calls, as its own type
 * checker sees it. uses.py runs it: `node typescript.mjs <the page's checkout> <a generated file>...` prints, for each
 * file, the "calls" and by interface the "fields" that are "read" and "sent".
 *
 * A name isn't looked up by its spelling. The checker says which property an expression means, through whatever the code
 * did with the value on the way (a Pick, a spread, a list's item), so `row.name` of one message is no use of another's.
 * A value may also be handed to a type that the page wrote itself, whose fields are then its own: every field that type
 * has a place for counts as read there (`handed`). What goes to `unknown` or `any` is lost sight of.
 *
 * A route has no type to follow, so it is found wherever one is handed to a function (`addresses`): by its key ("GET /week"),
 * which is any that the checker says it may be, or by its address. A page may have a function for it too, in a file that is
 * generated (typescript.py's calls): then it is found wherever the page has that function's name (`named`).
 */

import { createRequire } from "node:module";
import { relative, resolve } from "node:path";

const root = resolve(process.argv[2]);
const ts = createRequire(resolve(root, "package.json"))("typescript");
const generated = new Map(process.argv.slice(3).map((file) => [ts.sys.realpath(resolve(file)), { file, uses: {}, routes: [], answers: new Map(), made: new Map(), calls: new Set() }]));

const fail = (diagnostic) => {
  throw new Error(ts.flattenDiagnosticMessageText(diagnostic.messageText, "\n"));
};
let program, checker;       // of the project that is looked through: a page may be several, each with a tsconfig of its own

/** Whether a file is a library's. By where it is: the compiler also says so of a package of the page's own that is only linked
 * from node_modules, and has the path it really has. */
const library = (file) => file.fileName.includes("/node_modules/");

/** The generated fields a property stands for: one, or one of each part of a union. The two indexes at a file's end
 * (typescript.py's drop_in) are no message's. */
const INDEXES = ["components", "routes"];
const fields = new Map();
function meant(property) {
  if (!property) return [];
  if (!fields.has(property)) {
    fields.set(property, (property.declarations ?? []).flatMap((d) => {
      const of = generated.get(d.getSourceFile().fileName);
      return of && ts.isPropertySignature(d) && ts.isInterfaceDeclaration(d.parent) && !INDEXES.includes(d.parent.name.text) ? [{ of, type: d.parent.name.text, name: d.name.text }] : [];
    }));
  }
  return fields.get(property);
}

function note(how, property) {
  for (const { of, type, name } of meant(property)) ((of.uses[type] ??= {})[how] ??= new Set()).add(name);
}

/** Whether a type has a field that the page or the registry wrote, or worked out (`{ [N in Name]: Of }`, which nothing
 * declares), and not only a library's: worth following. */
const written = new Map();
function mine(type) {
  if (!written.has(type)) {
    written.set(type, checker.getPropertiesOfType(type).some((p) => !p.declarations || p.declarations.some((d) => {
      const source = d.getSourceFile();
      return !program.isSourceFileDefaultLibrary(source) && (!library(source) || generated.has(source.fileName));
    })));
  }
  return written.get(type);
}

/** Whether a type's fields may be worth following: a message, one of the page's own, or a list of them. */
const carrying = new Map();
function carries(type) {
  if (!carrying.has(type)) {
    carrying.set(type, false);     // while it is asked of a type that holds itself
    carrying.set(type, parts(type).some((t) => t.flags & ts.TypeFlags.Object && (mine(t)
      ? !checker.getSignaturesOfType(t, ts.SignatureKind.Call).length
      : t.objectFlags & ts.ObjectFlags.Reference && checker.getTypeArguments(t).some(carries))));
  }
  return carrying.get(type);
}

const parts = (type) => (type.isUnionOrIntersection() ? type.types.flatMap(parts) : [type]);
const property = (type, name) => parts(type).map((part) => checker.getPropertyOfType(part, name));

/** A value of one type goes where another is asked for: what the other has a place for is read from the one, and sent as
 * the other's. What the code then does with it, it does with the other's fields. */
const seen = new Set();
function handed(from, to) {
  if (from === to || seen.has(`${from.id} ${to.id}`)) return;
  seen.add(`${from.id} ${to.id}`);
  for (const a of parts(from)) {
    for (const b of parts(to)) {
      if (a === b || !(a.flags & b.flags & ts.TypeFlags.Object)) continue;
      const [inside, wanted] = [a, b].map((t) => (t.objectFlags & ts.ObjectFlags.Reference ? checker.getTypeArguments(t) : []));
      if (inside.length && a.target === b.target) {
        inside.forEach((type, i) => wanted[i] && handed(type, wanted[i]));
        continue;
      }
      if (!mine(a) || !mine(b)) continue;
      const any = checker.getIndexTypeOfType(b, ts.IndexKind.String);
      for (const has of checker.getPropertiesOfType(a)) {
        const place = checker.getPropertyOfType(b, has.name);
        if (!place && !any) continue;
        if (place !== has && !meant(place).some((f) => meant(has).includes(f))) {
          note("read", has);
          note("sent", place);
        }
        const there = place ? checker.getTypeOfSymbol(place) : any;
        handed(checker.getTypeOfSymbol(has), there);
      }
    }
  }
}

/** The names that an index may be: the word itself, or each one its type allows. */
function names(index) {
  if (ts.isStringLiteralLike(index)) return [index.text];
  return parts(checker.getTypeAtLocation(index)).filter((t) => t.isStringLiteral()).map((t) => t.value);
}

/** What is done to a field: `row.name = x` only gives it a value, and `row.count += 1` reads it too. */
function done(node) {
  const { left, operatorToken, operator } = node.parent;
  const { EqualsToken, FirstAssignment, LastAssignment, PlusPlusToken, MinusMinusToken } = ts.SyntaxKind;
  if (left === node && operatorToken?.kind === EqualsToken) return ["sent"];
  const both = left === node ? operatorToken?.kind >= FirstAssignment && operatorToken.kind <= LastAssignment : [PlusPlusToken, MinusMinusToken].includes(operator);
  return both ? ["read", "sent"] : ["read"];
}

/** Where a file has something from: by an import, by a re-export, or by an `import("...")` or a `require` in its midst. */
function source(node) {
  if (ts.isImportDeclaration(node)) return node.importClause && node.moduleSpecifier;       // without one, nothing is had from there
  if (ts.isExportDeclaration(node)) return node.moduleSpecifier;
  if (ts.isExternalModuleReference(node)) return node.expression;
  if (ts.isImportTypeNode(node)) return node.argument.literal;
  return ts.isCallExpression(node) && node.expression.kind === ts.SyntaxKind.ImportKeyword ? node.arguments[0] : undefined;
}

/** The texts an expression may come to, with \0 for each part that isn't known here. */
function texts(node, depth = 0) {
  const inside = (one) => texts(one, depth + 1);
  const both = (left, right) => left.flatMap((a) => right.map((b) => a + b)).slice(0, 16);
  if (depth > 8) return ["\0"];
  if (ts.isStringLiteralLike(node)) return [node.text];
  if (ts.isParenthesizedExpression(node) || ts.isAsExpression(node)) return inside(node.expression);
  if (ts.isTemplateExpression(node)) return node.templateSpans.reduce((all, one) => both(both(all, inside(one.expression)), [one.literal.text]), [node.head.text]);
  if (ts.isConditionalExpression(node)) return [...inside(node.whenTrue), ...inside(node.whenFalse)];
  if (ts.isBinaryExpression(node) && node.operatorToken.kind === ts.SyntaxKind.PlusToken) return both(inside(node.left), inside(node.right));
  if (ts.isIdentifier(node) || ts.isPropertyAccessExpression(node)) {
    let symbol = checker.getSymbolAtLocation(node);
    if (symbol && symbol.flags & ts.SymbolFlags.Alias) symbol = checker.getAliasedSymbol(symbol);
    const is = symbol?.valueDeclaration;
    if (is && (ts.isVariableDeclaration(is) || ts.isPropertyAssignment(is)) && is.initializer) return inside(is.initializer);
  }
  return ["\0"];
}

/** Whether an address is a route's: part by part, and a part that isn't known here is a parameter if the route has one there. */
function at(address, path) {
  const [is, has] = [address, path].map((one) => one.split("/"));
  if (is.length !== has.length) return 0;
  const fit = has.map((part, i) => (part.startsWith("{") ? (is[i] ? 2 : 0)
    : is[i] === part ? 3 : is[i].includes("\0") && is[i].split("\0").every((known) => part.includes(known)) ? 1 : 0));
  return fit.includes(0) ? 0 : fit.reduce((a, b) => a + b);
}

/** The object literal that an expression is, through the name it was given. */
function literal(node) {
  if (ts.isAsExpression(node) || ts.isSatisfiesExpression(node) || ts.isParenthesizedExpression(node)) return literal(node.expression);
  if (ts.isIdentifier(node)) {
    const is = checker.getSymbolAtLocation(node)?.valueDeclaration;
    return is && ts.isVariableDeclaration(is) && is.initializer ? literal(is.initializer) : undefined;
  }
  return ts.isObjectLiteralExpression(node) ? node : undefined;
}

/** The method that a call's options give, as each text it may be. None if they have none, or it can't be told. */
function method(options) {
  const said = literal(options)?.properties.findLast((p) => ts.isSpreadAssignment(p) || p.name?.text === "method");
  if (said && ts.isPropertyAssignment(said)) return texts(said.initializer);
  if (said && ts.isSpreadAssignment(said)) return method(said.expression);
  return [];
}

/** Whether something of a type may say a call's method, as fetch's options do. */
const says = (type) => parts(type).some((part) => part.flags & ts.TypeFlags.Object && checker.getPropertyOfType(part, "method"));

/** A function that is given any route may take one field out of the answer, in code that is about no route: that is read
 * by who calls it. Which field isn't seen, only what the call comes to, so each one that holds that type counts: rather one
 * too many than one that is used and not told of. A function that always comes to the same type is about no route's answer
 * (an address, a cache's key), or took the field in code of its own, where that is seen. */
function taken(answer, is) {
  const of = is.declaration && checker.getSignatureFromDeclaration(is.declaration);
  if (of && checker.getReturnTypeOfSignature(of) === checker.getReturnTypeOfSignature(is)) return;
  const nothing = ts.TypeFlags.Null | ts.TypeFlags.Undefined | ts.TypeFlags.Void | ts.TypeFlags.Any;
  const came = parts(checker.getAwaitedType(checker.getReturnTypeOfSignature(is)) ?? answer).filter((type) => !(type.flags & nothing));
  for (const field of parts(answer).flatMap((type) => checker.getPropertiesOfType(type))) {
    if (parts(checker.getTypeOfSymbol(field)).some((type) => came.includes(type))) note("read", field);
  }
}

/** A route that the page calls, by its key, through a function with these signatures. A key alone may be of any contract
 * that has it, and a function is of the one that it was generated from. */
function called(key, signatures, contract) {
  for (const { routes, calls, answers, of } of generated.values()) {
    if (!routes.includes(key) || (contract && of !== contract)) continue;
    calls.add(key);
    for (const is of signatures) taken(checker.getTypeFromTypeNode(answers.get(key)), is);
  }
}

/** The route that a name in `whole` stands for, when it is a function that was generated for one. It may be called, by itself
 * or by one of the ways the page gave it (`week.orNull`), or handed on to be. */
function named(symbol, whole) {
  if (symbol && symbol.flags & ts.SymbolFlags.Alias) symbol = checker.getAliasedSymbol(symbol);
  const is = symbol?.valueDeclaration;
  const from = is && generated.get(is.getSourceFile().fileName);
  const key = from?.made.get(is);
  if (!key) return;
  const { parent } = whole;
  const way = (ts.isPropertyAccessExpression(parent) || ts.isElementAccessExpression(parent)) && parent.expression === whole ? parent : whole;
  const call = ts.isCallExpression(way.parent) && way.parent.expression === way && checker.getResolvedSignature(way.parent);
  called(key, call ? [call] : checker.getSignaturesOfType(checker.getTypeAtLocation(way), ts.SignatureKind.Call), from.of);
}

/** What a name in the code means: in `{ week }` that is the value, not the field it is put in. */
const symbol = (node) => (ts.isShorthandPropertyAssignment(node.parent) ? checker.getShorthandAssignmentValueSymbol(node.parent) : checker.getSymbolAtLocation(node));

/** The routes among some expressions, by their keys or their addresses: a call's arguments, or what a function returns. An
 * address may be in two of them, its start and then the rest. Which method is among them too. Without one it is a GET, if
 * the call had a place to say another, and otherwise any of those at the address. */
const METHOD = /^(GET|POST|PUT|PATCH|DELETE)$/;
function addresses(given, call) {
  const known = given.map((one) => (ts.isObjectLiteralExpression(one) || ts.isFunctionLike(one) ? [] : texts(one)));
  const keys = given.flatMap((one) => parts(checker.getTypeAtLocation(one))).filter((type) => type.isStringLiteral()).map((type) => type.value);
  const is = call && checker.getResolvedSignature(call);
  for (const key of keys) called(key, is ? [is] : []);
  const all = [...known.flat(), ...known.flatMap((starts, i) => starts.flatMap((start) => (known[i + 1] ?? []).filter((rest) => rest.startsWith("/")).map((rest) => start + rest)))];
  const paths = all.map((text) => text.replace(/^(https?:\/\/[^/]*|\0)(?=\/)/, "").split("?")[0]).filter((text) => /^\/[^\0]/.test(text));
  if (!paths.length) return;
  let methods = [...given.flatMap(method), ...known.flat()].filter((text) => METHOD.test(text));
  if (!methods.length && call && !given.some((one) => says(checker.getTypeAtLocation(one)))) {
    const takes = checker.getResolvedSignature(call)?.parameters ?? [];
    if (takes.some((one) => says(checker.getTypeOfSymbolAtLocation(one, call)))) methods = ["GET"];
  }
  for (const { routes, calls } of generated.values()) {
    for (const address of paths) {
      const fits = routes.map((route) => [route, at(address, route.split(" ")[1])]).filter(([, fit]) => fit);
      const best = fits.filter(([, fit]) => fit === Math.max(...fits.map((one) => one[1]))).map(([route]) => route);
      const said = best.filter((route) => methods.includes(route.split(" ")[0]));
      for (const route of said.length ? said : best) calls.add(route);
    }
  }
}

function visit(node) {
  const other = source(node);
  if (other && ts.isStringLiteralLike(other) && !checker.getSymbolAtLocation(other)) {
    throw new Error(`${other.text} isn't installed, and what comes from it would be lost sight of`);
  }
  if ((ts.isCallExpression(node) || ts.isNewExpression(node)) && node.arguments) addresses(node.arguments, node);
  if (ts.isReturnStatement(node) && node.expression) addresses([node.expression]);
  if (ts.isArrowFunction(node) && !ts.isBlock(node.body)) addresses([node.body]);
  if (ts.isIdentifier(node) && !ts.isImportSpecifier(node.parent)) named(symbol(node), node.parent.name === node && ts.isPropertyAccessExpression(node.parent) ? node.parent : node);
  if (ts.isPropertyAccessExpression(node)) {
    for (const how of done(node)) note(how, checker.getSymbolAtLocation(node.name));
  } else if (ts.isElementAccessExpression(node)) {
    for (const name of names(node.argumentExpression)) {
      for (const p of property(checker.getTypeAtLocation(node.expression), name)) {
        named(p, node);
        for (const how of done(node)) note(how, p);
      }
    }
  } else if (ts.isIndexedAccessTypeNode(node) && ts.isLiteralTypeNode(node.indexType)) {
    for (const p of property(checker.getTypeAtLocation(node.objectType), node.indexType.literal.text)) note("read", p);
  } else if (ts.isBindingElement(node) && ts.isObjectBindingPattern(node.parent) && !node.dotDotDotToken) {
    const name = node.propertyName ?? node.name;
    for (const p of ts.isComputedPropertyName(name) ? [] : property(checker.getTypeAtLocation(node.parent), name.text)) {
      named(p, node.name);
      note("read", p);
    }
  } else if (ts.isBinaryExpression(node) && node.operatorToken.kind === ts.SyntaxKind.InKeyword) {
    for (const name of names(node.left)) for (const p of property(checker.getTypeAtLocation(node.right), name)) note("read", p);
  } else if (ts.isObjectLiteralExpression(node)) {
    const type = checker.getContextualType(node);
    for (const p of type ? node.properties : []) {
      if (p.name && !ts.isComputedPropertyName(p.name)) for (const q of property(type, p.name.text)) note("sent", q);
    }
  }
  if (ts.isAsExpression(node) || ts.isTypeAssertionExpression(node)) {
    let from = node.expression;
    while (ts.isAsExpression(from) || ts.isParenthesizedExpression(from)) from = from.expression;
    handed(checker.getTypeAtLocation(from), checker.getTypeAtLocation(node));
  } else if (ts.isExpression(node) && !ts.isObjectLiteralExpression(node)) {
    const from = checker.getTypeAtLocation(node);
    const to = carries(from) && checker.getContextualType(node);
    if (to) handed(from, to);
  }
  ts.forEachChild(node, visit);
}

/** Look through a project's own code, and through every project that its tsconfig refers to. */
const looked = new Set();
function look(path) {
  if (looked.has(path)) return;
  looked.add(path);
  const config = ts.getParsedCommandLineOfConfigFile(path, {}, { ...ts.sys, onUnRecoverableConfigFileDiagnostic: fail });
  for (const other of config.projectReferences ?? []) look(ts.resolveProjectReferencePath(other));
  program = ts.createProgram([...config.fileNames, ...generated.keys()].filter(ts.sys.fileExists), config.options);     // whether or not anything imports them
  checker = program.getTypeChecker();
  for (const known of [fields, written, carrying, seen]) known.clear();       // by the types of one checker
  for (const [name, one] of generated) {
    one.of = program.getSourceFile(name)?.text.split("\n", 1)[0];       // its contract, which its first line names
    const index = program.getSourceFile(name)?.statements.find((s) => ts.isInterfaceDeclaration(s) && s.name.text === "routes");
    one.routes = index?.members.map((member) => member.name.text) ?? [];
    const calls = (program.getSourceFile(name)?.statements ?? []).filter(ts.isVariableStatement).flatMap((s) => s.declarationList.declarations);
    one.made = new Map(calls.map((is) => [is, is.initializer.arguments[0].text]));
    one.answers = new Map(index?.members.map((member) => [member.name.text, member.type.members.find((m) => m.name.text === "answers").type]));
  }
  for (const file of program.getSourceFiles()) {
    if (library(file) || file.isDeclarationFile || generated.has(ts.sys.realpath(file.fileName))) continue;
    if (/(^|\/)(__tests__|tests|e2e)\/|\.(test|spec)\.tsx?$/.test(relative(root, file.fileName))) continue;
    visit(file);
  }
}
look(resolve(root, "tsconfig.json"));

// A package beside the page's own code may be a program too, such as its app for a phone. Its own tsconfig says how it is
// read, and the page's leaves it out.
const { workspaces = [] } = JSON.parse(ts.sys.readFile(resolve(root, "package.json")));
const packages = (workspaces.packages ?? workspaces).map((folder) => `${folder}/tsconfig.json`);
if (packages.length) ts.sys.readDirectory(root, [".json"], ["**/node_modules"], packages).sort().forEach(look);

const sorted = (set) => [...(set ?? [])].sort();
console.log(JSON.stringify(Object.fromEntries([...generated.values()].map(({ file, uses, calls }) => [file, {
  calls: sorted(calls),
  fields: Object.fromEntries(Object.entries(uses).sort().map(([type, { read, sent }]) => [type, { read: sorted(read), sent: sorted(sent) }])),
}]))));
