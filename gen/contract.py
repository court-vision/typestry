"""
Reads a service's contract, the OpenAPI 3.1 or 3.2 document its CI publishes to schemas/, into the few things
every language needs: types, routes and commands. Each writer (golang.py and its neighbours) and the
change check (changes.py) work from what this returns, so only this file knows OpenAPI.

It reads what pydantic writes for Python (FastAPI's document) and what schemars writes for Rust. Where the
two say the same thing in different words, the types that come out are the same.

    components/schemas   ids, sets of words, messages and choices between messages, each under its own name
    paths                routes the service serves, named by operationId
    webhooks             commands the service sends, named {object}/{handler}

Only what a route or command takes and answers is read; the rest of the document (FastAPI's validation
errors, say) is nobody's contract. Anything that couldn't be written faithfully is a ContractError that
names the place, never a guess: here when no language could, in `sayable` when only TypeScript can.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, replace
from typing import Any, Iterable, Iterator, Optional, Union

METHODS = ("get", "put", "post", "delete", "patch")
SCALARS = {"string": "text", "integer": "int", "number": "number", "boolean": "bool"}
FORMATS = {"date": "date", "date-time": "time"}   # a string in one of these forms

# What a value has to satisfy beyond its type. No language here checks them; the change check does, so
# that one end doesn't start refusing what the other has already sent.
LIMITS = ("minimum", "exclusiveMinimum", "maximum", "exclusiveMaximum", "multipleOf", "minLength", "maxLength",
          "pattern", "format", "minItems", "maxItems", "uniqueItems", "minProperties", "maxProperties",
          "propertyNames")

# The whole numbers schemars allows as a map's keys, which JSON writes as text.
WHOLE = (r"^-?\d+$", r"^\d+$")

# What a field left out reads as in every language here. Any other default has to be told to a reader.
EMPTY: dict[str, Any] = {"text": "", "int": 0, "number": 0, "bool": False}

# How a service marks a new word, or a new case of a choice, that its readers have before it sends it (changes.py).
FIRST = "x-readers-first"

# How a service says that an object it hands on is a message of another's contract, "billing/Invoice". On a message of its
# own, that it has the fields of the other's beside those it lists. WITHOUT lists the ones that it takes out.
THEIRS, WITHOUT = "x-message", "x-without"

UNSAID: Any = object()    # the default of a field whose service doesn't say what it reads as, left out


class ContractError(ValueError):
    """The document says something the registry can't write types for."""


@dataclass(frozen=True)
class Shape:
    """What a value looks like. `row` is an object and `any` is anything (null too), passed on unread, in its service's
    own words, or for a row in those of the contract it is from. `words` is one of a few values, or always the one, and `union` one of several shapes, where
    neither has a name of its own. `stream` is an answer of server-sent events: `words` is what each is called, and `parts`
    what its data is, if its service says."""

    kind: str          # text, int, number, bool, date, time, row, any, words, list, map, tuple, union, stream, named
    name: str = ""                     # named: which type. union: the field that tells its messages apart, if one does.
                                       # row: which message of another contract's, if it says (THEIRS)
    of: Optional["Shape"] = None       # list, map: of what
    parts: tuple["Shape", ...] = ()    # tuple: of what, in order. union: which shapes. stream: each event's data
    words: tuple[Any, ...] = ()        # words: which. union: the word in that field, for each of its messages. row: the
                                       # fields of the other contract's message that it is without (WITHOUT). stream: its events
    whole: bool = False                # map: its keys are whole numbers, which JSON writes as text
    nullable: bool = False             # an item of a list, map or tuple may be null, or a body. A field says so itself
    limits: dict[str, Any] = field(default_factory=dict, compare=False)     # the LIMITS it has

    def inside(self) -> tuple["Shape", ...]:
        """The shapes it is made of, one level down."""
        return self.parts or ((self.of,) if self.of else ())


@dataclass(frozen=True)
class Field:
    name: str
    shape: Shape
    says: str
    required: bool                     # always there
    nullable: bool                     # may be null
    deprecated: bool
    default: Any = None                # what it reads as when left out: null, a value, or UNSAID

    @property
    def left_out(self) -> str:
        """What a reader is told of a field left out, when that isn't null or its type's empty value."""
        if self.required or self.default is None or self.default is UNSAID or self.reads_empty:
            return ""
        return f"Left out, it reads as {json.dumps(self.default, ensure_ascii=False)}."

    @property
    def reads_empty(self) -> bool:
        """Whether, left out, it reads as what every language here has for its type with nothing in it."""
        empty = EMPTY.get(self.shape.kind)
        return (not self.required and not self.nullable and empty is not None and self.default == empty
                and isinstance(self.default, bool) == isinstance(empty, bool))      # to Python, False is 0


@dataclass(frozen=True)
class Scalar:
    """A plain value with a name of its own: an id, mostly."""

    name: str
    says: str
    shape: Shape


@dataclass(frozen=True)
class Words:
    """A closed set of words, each with what it means ("" when the service doesn't say)."""

    name: str
    says: str
    words: dict[str, str]
    first: frozenset[str] = frozenset()    # the ones marked FIRST


@dataclass(frozen=True)
class Message:
    name: str
    says: str
    fields: dict[str, Field]
    closed: bool = False               # its service refuses a field it doesn't know
    over: Optional[Shape] = None       # the message of another contract's whose fields it has too, a row (THEIRS)


@dataclass(frozen=True)
class Choice:
    """One of several messages, told apart by the word in the field they all have."""

    name: str
    says: str
    tag: str                           # that field
    cases: dict[str, str]              # its word -> the message's name
    first: frozenset[str] = frozenset()    # the words of the cases marked FIRST


Type = Union[Scalar, Words, Message, Choice]


@dataclass(frozen=True)
class Route:
    """A call the service answers."""

    name: str
    method: str
    path: str
    params: dict[str, Field]           # the ones in the path, in order
    query: dict[str, Field]            # the ones after the ?
    security: tuple[str, ...]          # the document's name for what the caller shows, or for each that will do. "" is nothing
    takes: Optional[Shape]
    answers: Optional[Shape]
    says: str
    deprecated: bool


@dataclass(frozen=True)
class Command:
    """A call the service sends, through Restate, to a handler of an object."""

    object: str
    handler: str
    takes: Optional[Shape]
    answers: Optional[Shape]
    says: str
    deprecated: bool

    @property
    def called(self) -> str:
        return f"{self.object}/{self.handler}"


@dataclass
class Contract:
    service: str
    title: str
    says: str
    types: dict[str, Type] = field(default_factory=dict)    # in the order they are first used
    called: dict[str, str] = field(default_factory=dict)    # the document's name for one -> its name here
    routes: list[Route] = field(default_factory=list)
    commands: list[Command] = field(default_factory=list)

    def all(self, kind: type) -> Iterator[Any]:
        return (t for t in self.types.values() if isinstance(t, kind))

    def theirs(self) -> dict[str, set[str]]:
        """The messages of other contracts that it hands on (THEIRS), and the fields it takes out of each."""
        found: dict[str, set[str]] = {}
        todo = [t.over for t in self.all(Message) if t.over]
        todo += [end for call in (*self.routes, *self.commands) for end in (call.takes, call.answers) if end]
        todo += [f.shape for of in (*(t.fields for t in self.all(Message)), *(of for r in self.routes for of in (r.params, r.query))) for f in of.values()]
        while todo:
            shape = todo.pop()
            todo += shape.inside()
            if shape.kind == "row" and shape.name:
                found.setdefault(shape.name, set()).update(shape.words)
        return dict(sorted(found.items()))

    def only(self, names: Iterable[str]) -> Contract:
        """The contract as it would be with these alone: routes, by their names, types, and all that is in either."""
        names = dict.fromkeys(names)
        routes = [r for r in self.routes if r.name in names]
        if odd := names.keys() - {r.name for r in routes} - self.types.keys():
            raise ContractError(f"{self.service} has no route or type called {', '.join(sorted(odd))}")
        shapes = [end for r in routes for end in (r.takes, r.answers, *(f.shape for f in (*r.params.values(), *r.query.values())))]
        met = self.met([*shapes, *(Shape("named", name) for name in names if name in self.types)])
        return replace(self, types={name: t for name, t in self.types.items() if name in met}, routes=routes, commands=[],
                       called={source: name for source, name in self.called.items() if name in met})

    def within(self, shapes: Iterable[Optional[Shape]]) -> set[str]:
        """The messages that values of these shapes hold, by name, however deep."""
        return {name for name in self.met(shapes) if isinstance(self.types[name], Message)}

    def met(self, shapes: Iterable[Optional[Shape]]) -> set[str]:
        """Every type that these shapes name, and that those do."""
        found, todo = set(), [shape for shape in shapes if shape]
        while todo:
            shape = todo.pop()
            todo += shape.inside()
            if shape.kind == "named" and shape.name not in found:
                found.add(shape.name)
                t = self.types[shape.name]
                todo += [f.shape for f in t.fields.values()] if isinstance(t, Message) else ()
                todo += [Shape("named", name) for name in t.cases.values()] if isinstance(t, Choice) else ()
        return found


class Names:
    """Two names in a contract may come out as one in a language (team_id and TeamId): say so, don't write it."""

    def __init__(self, language: str, taken: Optional[dict[str, str]] = None) -> None:
        self.language, self.taken = language, dict(taken or {})

    def __call__(self, name: str, what: str) -> str:
        if self.taken.setdefault(name, what) != what:
            raise ContractError(f"{self.language}: {what} and {self.taken[name]} would both be {name}")
        return name


def sayable(contract: Contract, language: str, *, unions: bool = False, query: bool = False) -> None:
    """Refuse what only TypeScript can say as it is. Go has no type for a value of several kinds, can't tell a field left
    out from null, and has a route be its path and a body. Python has the first (`unions`) and the last (`query`). In both,
    a set of words is worth a name."""
    def refuse(where: str, why: str) -> None:
        raise ContractError(f"{language}: {where} {why}")

    def look(where: str, shape: Optional[Shape]) -> None:
        if shape and shape.kind == "stream":
            refuse(where, "with a stream of events; a contract is of messages")
        for part in shape.inside() if shape else ():
            look(where, part)
        if shape and shape.kind == "union" and not unions:
            refuse(where, f"is one of {len(shape.parts)} shapes; a message has one; a choice gets a name of its own")
        if shape and shape.kind == "words" and (len(shape.words) > 1 or not isinstance(shape.words[0], str)):
            refuse(where, f"is one of {len(shape.words)} values; a set of words gets a name of its own")

    def named(where: str, f: Field) -> None:
        if not re.fullmatch(r"[a-z][A-Za-z0-9_]*", f.name):
            refuse(f"{where}{f.name}", "is not a lower_case or camelCase name")
        look(f"{where}{f.name}", f.shape)

    for call in (*contract.routes, *contract.commands):
        where = f"{call.method} {call.path}" if isinstance(call, Route) else f"command {call.object}/{call.handler}"
        if isinstance(call, Route) and call.query and not query:
            refuse(where, f"takes {', '.join(call.query)} outside its path and body; put it in the body")
        for f in call.query.values() if isinstance(call, Route) else ():
            named(f"{where} ?", f)
        for end, shape in (("takes", call.takes), ("answers", call.answers)):
            look(f"{where} {end}", shape)
            if shape and shape.nullable:
                refuse(f"{where} {end}", "what may be null or left out; say it is required, or put it in a message")
    for message in contract.all(Message):
        if message.over:
            refuse(message.name, f"has the fields of {message.over.name} beside its own; put that in a field")
        for f in message.fields.values():
            named(f"{message.name}.", f)
            if f.nullable and not f.required and f.default is not None:
                # Leaving it out and sending null would be two things.
                refuse(f"{message.name}.{f.name}", f"defaults to {f.default!r}, which a reader takes for null")


def read(service: str, document: dict[str, Any]) -> Contract:
    if not re.fullmatch(r"[a-z][a-z0-9-]*", service):
        raise ContractError(f"{service!r} is not a service's name (lower-case letters, digits, hyphens)")
    if not str(document.get("openapi", "")).startswith(("3.1", "3.2")):
        raise ContractError(f"{service} is not an OpenAPI 3.1 or 3.2 document")
    return _Reader(service, document).contract


def _says(schema: dict[str, Any]) -> str:
    return " ".join(str(schema.get("description") or "").split())


def _limits(schema: dict[str, Any]) -> dict[str, Any]:
    return {k: schema[k] for k in LIMITS if k in schema}


class _Reader:
    def __init__(self, service: str, document: dict[str, Any]):
        info = document.get("info", {})
        self.schemas = document.get("components", {}).get("schemas", {})
        self.contract = Contract(service, info.get("title", service), _says(info))
        for name, method, op in self._operations(document.get("webhooks", {})):
            if not re.fullmatch(r"[A-Z][A-Za-z0-9]*/[a-z][A-Za-z0-9_]*", name):
                raise ContractError(f"webhook {name}: a command is named Object/handler")
            obj, handler = name.split("/")
            self.contract.commands.append(Command(obj, handler, *self._ends(f"command {name}", op), _says(op),
                                                  bool(op.get("deprecated"))))
        for path, method, op in self._operations(document.get("paths", {})):
            where = f"{method.upper()} {path}"
            name = op.get("operationId") or ""
            if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
                raise ContractError(f"{where}: its operationId is {name!r}, not a lower_case name")
            if any(r.name == name for r in self.contract.routes):
                raise ContractError(f"{where}: another route is called {name} too")
            if odd := [p for p in re.findall(r"\{([^}]*)\}", path) if not re.fullmatch(r"[a-z][a-z0-9_]*", p)]:
                raise ContractError(f"{where}: {odd[0]!r} in its path is not a lower_case name")
            given: dict[str, dict[str, Field]] = {"path": {}, "query": {}}
            for p in op.get("parameters", ()):
                if p["in"] not in given:
                    raise ContractError(f"{where}: takes {p['name']} in its {p['in']}; put it in the body")
                about = {**p.get("schema", {}), **{k: p[k] for k in ("description", "deprecated") if k in p}}
                mark = "?" if p["in"] == "query" else ""
                given[p["in"]][p["name"]] = self._field(f"{where} {mark}{p['name']}", p["name"], about, bool(p.get("required")))
            params = {p: given["path"].get(p) or Field(p, Shape("text"), "", True, False, False) for p in re.findall(r"\{([^}]+)\}", path)}
            security = tuple(" and ".join(sorted(one)) for one in op.get("security", document.get("security", ())))
            self.contract.routes.append(Route(name, method.upper(), path, params, given["query"], security,
                                              *self._ends(where, op), _says(op), bool(op.get("deprecated"))))

    @staticmethod
    def _operations(items: dict[str, Any]) -> Iterator[tuple[str, str, dict[str, Any]]]:
        """Each with the parameters its path declares for them all, before its own, which win."""
        return ((name, method, {**item[method], "parameters": [*item.get("parameters", ()), *item[method].get("parameters", ())]})
                for name, item in items.items() for method in METHODS if method in item)

    def _ends(self, where: str, op: dict[str, Any]) -> tuple[Optional[Shape], Optional[Shape]]:
        """What an operation takes and answers. Other answers than its 2xx are not its contract."""
        good = [r for status, r in op.get("responses", {}).items() if status.startswith("2")]
        if len(good) > 1:
            raise ContractError(f"{where}: has {len(good)} good answers; one message says which happened")
        asked = op.get("requestBody") or {}
        takes = self._body(f"{where} takes", asked)
        if takes and takes.nullable and asked.get("required"):
            raise ContractError(f"{where} takes: has to be there and may be null; let it be left out")
        if takes and not asked.get("required"):
            takes = replace(takes, nullable=True)
        return takes, self._body(f"{where} answers", *good)

    def _body(self, where: str, part: Optional[dict[str, Any]] = None) -> Optional[Shape]:
        content = (part or {}).get("content")
        if not content:
            return None
        if "text/event-stream" in content:
            return self._stream(where, content["text/event-stream"].get("itemSchema", {}))
        if "application/json" not in content:
            raise ContractError(f"{where}: {', '.join(content)}, which isn't JSON")
        return self._item(where, content["application/json"].get("schema", True))

    def _stream(self, where: str, item: Any) -> Shape:
        """Server-sent events, as OpenAPI 3.2 says them: `itemSchema` is an event, or `oneOf` them, each with its name and
        with JSON in its data. One without a name is a `message`, which is what a browser calls it."""
        def said(schema: Any) -> dict[str, Any]:
            schema = {} if schema is True else schema
            return self.schemas[self._ref(where, schema)] if "$ref" in schema else schema

        events: dict[str, Shape] = {}
        item = said(item)
        for one in map(said, item.get("oneOf") or [item]):
            event, data = (one.get("properties", {}).get(key, {}) for key in ("event", "data"))
            name = event.get("const") or "message"
            if "contentSchema" not in data:
                if one is item:     # nothing is said of its events
                    break
                raise ContractError(f"{where}: its {name} event doesn't say what its data is (contentSchema)")
            if name in events:
                raise ContractError(f"{where}: has two events called {name}")
            events[name] = self._item(f"{where}, {name}", data["contentSchema"])
        return Shape("stream", words=tuple(events), parts=tuple(events.values()))

    def _shape(self, where: str, schema: Any) -> tuple[Shape, bool]:
        """The shape of a schema, and whether it may be null."""
        if schema is True or isinstance(schema, dict) and not schema.keys() - {"title", "description", "default", "deprecated"}:
            return Shape("any"), False
        if not isinstance(schema, dict):
            raise ContractError(f"{where}: can't write a type for {schema!r}")
        if odd := [mark for mark in (THEIRS, WITHOUT) if mark in schema and schema.get("type") != "object"]:
            raise ContractError(f"{where}: has {odd[0]}, and is not an object")
        if "$ref" in schema:
            return Shape("named", self._type(self._ref(where, schema)), limits=_limits(schema)), False
        for union in ("anyOf", "oneOf"):
            if union in schema:
                return self._union(where, schema[union], schema.get("discriminator", {}))
        if "const" in schema or "enum" in schema:
            values = [schema["const"]] if "const" in schema else schema["enum"]
            words = tuple(v for v in values if v is not None)
            if not words or any(isinstance(v, (dict, list)) for v in words):
                raise ContractError(f"{where}: can't write a type for {_brief(schema)}")
            return Shape("words", words=words), None in values
        kind = schema.get("type")
        if isinstance(kind, list):      # ["integer", "null"], as schemars writes it
            return self._union(where, [{**schema, "type": k} if k != "null" else {"type": k} for k in kind], {})
        if kind == "string" and schema.get("format") in FORMATS:
            return Shape(FORMATS[schema["format"]]), False
        if kind in SCALARS:
            return Shape(SCALARS[kind], limits=_limits(schema)), False
        if kind == "array" and "prefixItems" in schema:
            parts = schema["prefixItems"]
            most = len(parts) if schema.get("items") is False else schema.get("maxItems")
            if not parts or not schema.get("minItems") == most == len(parts):
                raise ContractError(f"{where}: is a list whose first {len(parts)} items differ; a tuple has all of them, "
                                    "and no more")
            return Shape("tuple", parts=tuple(self._item(f"{where}, part {i}", s) for i, s in enumerate(parts, 1)),
                         limits={k: v for k, v in _limits(schema).items() if k not in ("minItems", "maxItems")}), False
        if kind == "array":
            return Shape("list", of=self._item(f"{where}, an item", schema.get("items", True)), limits=_limits(schema)), False
        if kind == "object":
            return self._object(where, schema), False
        raise ContractError(f"{where}: can't write a type for {_brief(schema)}")

    def _ref(self, where: str, schema: dict[str, Any]) -> str:
        """Which of the document's schemas a reference is to."""
        source = schema["$ref"].removeprefix("#/components/schemas/")
        if source not in self.schemas:
            raise ContractError(f"{where}: {schema['$ref']} is not in the document")
        return source

    def _union(self, where: str, some: list[Any], tells: dict[str, Any]) -> tuple[Shape, bool]:
        """One shape or null, mostly. Of several, each is a part, by the word that tells it if a field does."""
        shapes = [s for s in some if s != {"type": "null"}]
        null = len(shapes) < len(some)
        cases = tells.get("mapping", {})
        if not shapes:
            raise ContractError(f"{where}: is always null")
        if cases and {s.get("$ref") for s in shapes} == set(cases.values()):
            parts = tuple(self._item(where, {"$ref": case}) for case in cases.values())
            return Shape("union", tells["propertyName"], parts=parts, words=tuple(cases)), null
        read = [self._shape(where, s) for s in shapes]
        null = null or any(nullable for _, nullable in read)
        return (read[0][0] if len(read) == 1 else Shape("union", parts=tuple(shape for shape, _ in read))), null

    def _item(self, where: str, schema: Any) -> Shape:
        shape, nullable = self._shape(where, schema)
        return replace(shape, nullable=nullable)

    def _object(self, where: str, schema: dict[str, Any]) -> Shape:
        """An object with no name of its own: a map, or a row."""
        named, keyed, rest = (schema.get(k) for k in ("properties", "patternProperties", "additionalProperties"))
        limits = _limits(schema)
        if "propertyNames" in limits:       # pydantic's way to say which words are a map's keys
            names = limits["propertyNames"]
            names = self.schemas[self._ref(where, names)] if "$ref" in names else names
            if "enum" in names:
                limits = {**{k: v for k, v in limits.items() if k != "propertyNames"}, "keys": sorted(names["enum"])}
        if named is None and keyed is None:
            if rest in (None, True):
                name, without = self._theirs(where, schema)
                return Shape("row", name, words=without, limits=limits)
            if rest is not False:
                return Shape("map", of=self._item(f"{where}, an item", rest), limits=limits)
        elif rest is False and named is None and keyed and len(keyed) == 1 and set(keyed) <= set(WHOLE):
            (pattern, of), = keyed.items()
            return Shape("map", of=self._item(f"{where}, an item", of), whole=True, limits={**limits, "pattern": pattern})
        elif rest is False and named and keyed is None and "required" not in schema:
            # A map whose keys are a set of words: schemars names each, all with the one shape.
            of, *others = named.values()
            if all(other == of for other in others):
                return Shape("map", of=self._item(f"{where}, an item", of), limits={**limits, "keys": sorted(named)})
        raise ContractError(f"{where}: can't write a type for {_brief(schema)}; a message gets a name of its own")

    @staticmethod
    def _theirs(where: str, schema: dict[str, Any]) -> tuple[str, tuple[str, ...]]:
        """Which message of another contract's an object is, if it says, and the fields it is without."""
        name, without = schema.get(THEIRS, ""), schema.get(WITHOUT, [])
        if name != "" and not re.fullmatch(r"[a-z][a-z0-9-]*/[A-Z][A-Za-z0-9]*", str(name)):
            raise ContractError(f"{where}: its {THEIRS} is {name!r}, not a document and a message of it, as billing/Invoice is")
        if WITHOUT in schema and not (name and without and isinstance(without, list) and all(isinstance(key, str) for key in without)):
            raise ContractError(f"{where}: its {WITHOUT} is {without!r}, not a list of the fields it takes out of the message in {THEIRS}")
        return name, tuple(sorted(without))

    def _type(self, source: str) -> str:
        """Read the named schema into the contract's types, with what it holds, and answer its name there: the
        document's in CamelCase, as pydantic has marks in some (DraftKeeper-Input, or schemas__player__GameLog)."""
        types, called, schema = self.contract.types, self.contract.called, self.schemas[source]
        if source in called:
            return called[source]
        name = camel(source)
        if not name[:1].isalpha():
            raise ContractError(f"{source}: is not a type's name")
        if name in types:
            raise ContractError(f"{source}: would be {name}, which is another type's name")
        called[source] = name
        some = schema.get("oneOf") or schema.get("anyOf") or ()
        if "properties" in schema and not some:
            self._message(name, schema)
        elif (words := _words(schema)) is not None:
            types[name] = Words(name, _says(schema), words, frozenset(_first(schema)))
        elif "enum" in schema:
            raise ContractError(f"{name}: is not a set of words, or doesn't say what each of them means")
        elif len(some) > 1 and {"type": "null"} not in some:
            self._choice(name, schema, some)
        else:
            shape, nullable = self._shape(name, schema)
            if nullable or shape.kind not in SCALARS.values():
                raise ContractError(f"{name}: is not a plain value, a set of words, a message or a choice between messages")
            types[name] = Scalar(name, _says(schema), shape)
        return name

    def _message(self, name: str, schema: dict[str, Any]) -> None:
        if isinstance(schema.get("additionalProperties"), dict) or "patternProperties" in schema:
            raise ContractError(f"{name}: holds a map beside its own fields; put the map in a field")
        over, without = self._theirs(name, schema)
        closed = schema.get("additionalProperties") is False
        if over and closed:
            raise ContractError(f"{name}: refuses a field it doesn't list, and has those of {over} too")
        message = Message(name, _says(schema), {}, closed, Shape("row", over, words=without) if over else None)
        self.contract.types[name] = message               # in before its fields: one may hold it again
        for key, part in schema["properties"].items():
            message.fields[key] = self._field(f"{name}.{key}", key, part, key in schema.get("required", ()))

    def _choice(self, name: str, schema: dict[str, Any], some: list[dict[str, Any]]) -> None:
        """A choice between messages. Rust writes each case out, so it is called by the choice and its word (PressPlace);
        pydantic's are messages with names of their own. What it has beside the choice is in every case."""
        beside = {key: schema[key] for key in ("properties", "required") if key in schema}
        whole = [self._case(name, case, beside) for case in some]
        tag = schema.get("discriminator", {}).get("propertyName") or next(
            (key for key in whole[0].get("properties", {}) if all(_word(case, key) for case in whole)), None)
        if not tag or not all(_word(case, tag) for case in whole):
            raise ContractError(f"{name}: is one of {len(some)} shapes; they need a field, always there, whose word "
                                "says which")
        cases: dict[str, str] = {}
        first = frozenset(_word(case, tag) for case in whole if case.get(FIRST))
        self.contract.types[name] = Choice(name, _says(schema), tag, cases, first)
        for case, read in zip(some, whole):
            word = _word(read, tag)
            if word in cases:
                raise ContractError(f"{name}: two of its cases have {word} as their {tag}")
            if case.keys() == {"$ref"} and not beside:
                cases[word] = self._type(self._ref(name, case))
                continue
            cases[word] = name + camel(word)
            if cases[word] in self.schemas or cases[word] in self.contract.types:
                raise ContractError(f"{name}'s {word} case would be {cases[word]}, which is another type's name")
            self._message(cases[word], {**read, "properties": {tag: read["properties"][tag], **read["properties"]}})

    def _case(self, name: str, case: dict[str, Any], beside: dict[str, Any]) -> dict[str, Any]:
        """A case with everything it holds: one that is a message of its own plus a tag is written as a reference."""
        base = self.schemas[self._ref(name, case)] if "$ref" in case else {}
        parts = (base, case, beside)
        return {**base, **case, "properties": {key: of for part in parts for key, of in part.get("properties", {}).items()},
                "required": [key for part in parts for key in part.get("required", ())]}

    def _field(self, where: str, name: str, schema: Any, required: bool) -> Field:
        shape, nullable = self._shape(where, schema)
        about = schema if isinstance(schema, dict) else {}
        default = about.get("default", None if nullable or shape.kind == "any" else UNSAID)
        return Field(name, shape, _says(about), required, nullable, bool(about.get("deprecated")), default)


def camel(text: str) -> str:
    return "".join(w[0].upper() + w[1:] for w in re.findall(r"[A-Za-z0-9]+", text))


def _word(message: dict[str, Any], key: str) -> str:
    """The one word a message's field always is, if it is one."""
    schema = message.get("properties", {}).get(key)
    word = schema.get("const") if isinstance(schema, dict) else None
    return word if isinstance(word, str) and key in message.get("required", ()) else ""


def _words(schema: dict[str, Any]) -> Optional[dict[str, str]]:
    """The words of a set, each with what it means, or None when it isn't one. pydantic lists them in one enum;
    schemars writes one with a meaning as a const of its own, after an enum of those without."""
    if "enum" in schema:
        words, means = schema["enum"], schema.get("x-enum-descriptions")
        means = [""] * len(words) if means is None else means
        good = schema.get("type") == "string" and words and len(means) == len(words) and all(isinstance(w, str) for w in words)
        return dict(zip(words, means)) if good else None
    if "const" in schema:
        return {schema["const"]: _says(schema)} if isinstance(schema["const"], str) else None
    found: dict[str, str] = {}
    for part in schema.get("oneOf") or schema.get("anyOf") or ():
        if not isinstance(part, dict) or (words := _words(part)) is None:
            return None
        found.update(words)
    return found or None


def _first(schema: dict[str, Any]) -> list[str]:
    """The words of a set that are marked FIRST: one with a const of its own is marked there, and beside an enum the
    mark is a list of them, or true for them all."""
    if "enum" in schema:
        marked = schema.get(FIRST) or ()
        return list(schema["enum"] if marked is True else marked)
    if "const" in schema:
        return [schema["const"]] if schema.get(FIRST) else []
    return [word for part in schema.get("oneOf") or schema.get("anyOf") or () for word in _first(part)]


def _brief(schema: dict[str, Any]) -> str:
    text = str({k: v for k, v in schema.items() if k not in ("title", "description")})
    return text if len(text) <= 120 else text[:117] + "..."
