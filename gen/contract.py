"""
Reads a service's contract, the OpenAPI 3.1 document its CI publishes to schemas/, into the few things
every language needs: types, routes and commands. Each writer (golang.py and its neighbours) and the
change check (changes.py) work from what this returns, so only this file knows OpenAPI.

It reads what pydantic writes for Python (FastAPI's document) and what schemars writes for Rust. Where the
two say the same thing in different words, the types that come out are the same.

    components/schemas   ids, sets of words, messages and choices between messages, each under its own name
    paths                routes the service serves, named by operationId
    webhooks             commands the service sends, named {object}/{handler}

Only what a route's or command's body or answer holds is read; the rest of the document (FastAPI's
validation errors, say) is nobody's contract. Anything the writers couldn't write faithfully is a
ContractError that names the place, never a guess.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, replace
from typing import Any, Iterator, Optional, Union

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

UNSAID: Any = object()    # the default of a field whose service doesn't say what it reads as, left out


class ContractError(ValueError):
    """The document says something the registry can't write types for."""


@dataclass(frozen=True)
class Shape:
    """What a value looks like. `row` is an object and `any` is anything (null too), passed on unread, in its
    service's own words."""

    kind: str                          # text, int, number, bool, date, time, row, any, word, list, map, tuple, named
    name: str = ""                     # named: which type. word: the one word it always is
    of: Optional["Shape"] = None       # list, map: of what
    parts: tuple["Shape", ...] = ()    # tuple: of what, in order
    whole: bool = False                # map: its keys are whole numbers, which JSON writes as text
    nullable: bool = False             # an item of a list, map or tuple: may be null. A field says so itself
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
        return (not self.required and empty is not None and self.default == empty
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
    params: tuple[str, ...]            # the ones in the path, in order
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


@dataclass
class Contract:
    service: str
    title: str
    says: str
    types: dict[str, Type] = field(default_factory=dict)    # in the order they are first used
    routes: list[Route] = field(default_factory=list)
    commands: list[Command] = field(default_factory=list)

    def all(self, kind: type) -> Iterator[Any]:
        return (t for t in self.types.values() if isinstance(t, kind))


class Names:
    """Two names in a contract may come out as one in a language (team_id and TeamId): say so, don't write it."""

    def __init__(self, language: str, taken: Optional[dict[str, str]] = None) -> None:
        self.language, self.taken = language, dict(taken or {})

    def __call__(self, name: str, what: str) -> str:
        if self.taken.setdefault(name, what) != what:
            raise ContractError(f"{self.language}: {what} and {self.taken[name]} would both be {name}")
        return name


def read(service: str, document: dict[str, Any]) -> Contract:
    if not re.fullmatch(r"[a-z][a-z0-9-]*", service):
        raise ContractError(f"{service!r} is not a service's name (lower-case letters, digits, hyphens)")
    if not str(document.get("openapi", "")).startswith("3.1"):
        raise ContractError(f"{service} is not an OpenAPI 3.1 document")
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
            if loose := [p["name"] for p in op.get("parameters", ()) if p["in"] != "path"]:
                raise ContractError(f"{where}: takes {', '.join(loose)} outside its path and body; put it in the body")
            self.contract.routes.append(Route(name, method.upper(), path, tuple(re.findall(r"\{([^}]+)\}", path)),
                                              *self._ends(where, op), _says(op), bool(op.get("deprecated"))))

    @staticmethod
    def _operations(items: dict[str, Any]) -> Iterator[tuple[str, str, dict[str, Any]]]:
        return ((name, method, item[method]) for name, item in items.items() for method in METHODS if method in item)

    def _ends(self, where: str, op: dict[str, Any]) -> tuple[Optional[Shape], Optional[Shape]]:
        """What an operation takes and answers. Other answers than its 2xx are not its contract."""
        good = [r for status, r in op.get("responses", {}).items() if status.startswith("2")]
        if len(good) > 1:
            raise ContractError(f"{where}: has {len(good)} good answers; one message says which happened")
        return self._body(f"{where} takes", op.get("requestBody")), self._body(f"{where} answers", *good)

    def _body(self, where: str, part: Optional[dict[str, Any]] = None) -> Optional[Shape]:
        schema = (part or {}).get("content", {}).get("application/json", {}).get("schema")
        if not schema:
            return None
        shape, nullable = self._shape(where, schema)
        if nullable:
            raise ContractError(f"{where}: may be null; put it in a message")
        return shape

    def _shape(self, where: str, schema: Any) -> tuple[Shape, bool]:
        """The shape of a schema, and whether it may be null."""
        if schema is True or isinstance(schema, dict) and not schema.keys() - {"title", "description", "default", "deprecated"}:
            return Shape("any"), False
        if not isinstance(schema, dict):
            raise ContractError(f"{where}: can't write a type for {schema!r}")
        if "$ref" in schema:
            name = schema["$ref"].removeprefix("#/components/schemas/")
            if name not in self.schemas:
                raise ContractError(f"{where}: {schema['$ref']} is not in the document")
            self._type(name)
            return Shape("named", name, limits=_limits(schema)), False
        for union in ("anyOf", "oneOf"):
            if union in schema:
                some = [s for s in schema[union] if s != {"type": "null"}]
                if len(some) != 1:
                    raise ContractError(f"{where}: is one of {len(some)} shapes; a message has one; a choice or a set of "
                                        "words gets a name of its own")
                shape, nullable = self._shape(where, some[0])
                return shape, nullable or len(some) < len(schema[union])
        kind = schema.get("type")
        if isinstance(kind, list):      # ["integer", "null"], as schemars writes it
            some = [k for k in kind if k != "null"]
            if len(some) != 1:
                raise ContractError(f"{where}: is one of {len(some)} shapes; a message has one")
            return self._shape(where, {**schema, "type": some[0]})[0], len(some) < len(kind)
        if kind == "string" and schema.get("format") in FORMATS:
            return Shape(FORMATS[schema["format"]]), False
        if kind == "string" and isinstance(schema.get("const"), str):
            return Shape("word", schema["const"]), False
        if kind in SCALARS and "enum" not in schema and "const" not in schema:
            return Shape(SCALARS[kind], limits=_limits(schema)), False
        if kind == "array" and "prefixItems" in schema:
            parts = schema["prefixItems"]
            if not parts or not schema.get("minItems") == schema.get("maxItems", len(parts)) == len(parts):
                raise ContractError(f"{where}: is a list whose first {len(parts)} items differ; a tuple has all of them")
            return Shape("tuple", parts=tuple(self._item(f"{where}, part {i}", s) for i, s in enumerate(parts, 1))), False
        if kind == "array" and "items" in schema:
            return Shape("list", of=self._item(f"{where}, an item", schema["items"]), limits=_limits(schema)), False
        if kind == "object":
            return self._object(where, schema), False
        raise ContractError(f"{where}: can't write a type for {_brief(schema)}")

    def _item(self, where: str, schema: Any) -> Shape:
        shape, nullable = self._shape(where, schema)
        return replace(shape, nullable=nullable)

    def _object(self, where: str, schema: dict[str, Any]) -> Shape:
        """An object with no name of its own: a map, or a row."""
        named, keyed, rest = (schema.get(k) for k in ("properties", "patternProperties", "additionalProperties"))
        limits = _limits(schema)
        if named is None and keyed is None:
            if rest in (None, True):
                return Shape("row", limits=limits)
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

    def _type(self, name: str) -> None:
        """Read the named schema into the contract's types, with what it holds."""
        types, schema = self.contract.types, self.schemas[name]
        if name in types:
            return
        if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", name):
            raise ContractError(f"{name}: is not a CamelCase name")
        if "properties" in schema:
            self._message(name, schema)
        elif (words := _words(schema)) is not None:
            types[name] = Words(name, _says(schema), words, frozenset(_first(schema)))
        elif "enum" in schema:
            raise ContractError(f"{name}: is not a set of words, or doesn't say what each of them means")
        elif len(some := schema.get("oneOf") or schema.get("anyOf") or ()) > 1 and {"type": "null"} not in some:
            self._choice(name, schema, some)
        else:
            shape, nullable = self._shape(name, schema)
            if nullable or shape.kind not in SCALARS.values():
                raise ContractError(f"{name}: is not a plain value, a set of words, a message or a choice between messages")
            types[name] = Scalar(name, _says(schema), shape)

    def _message(self, name: str, schema: dict[str, Any]) -> None:
        if isinstance(schema.get("additionalProperties"), dict) or "patternProperties" in schema:
            raise ContractError(f"{name}: holds a map beside its own fields; put the map in a field")
        message = Message(name, _says(schema), {}, closed=schema.get("additionalProperties") is False)
        self.contract.types[name] = message               # in before its fields: one may hold it again
        for key, part in schema["properties"].items():
            message.fields[key] = self._field(f"{name}.{key}", key, part, key in schema.get("required", ()))

    def _choice(self, name: str, schema: dict[str, Any], some: list[dict[str, Any]]) -> None:
        """A choice between messages. Rust writes each case out, so it is called by the choice and its word (PressPlace);
        pydantic's are messages with names of their own."""
        whole = [self._case(name, case) for case in some]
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
            if case.keys() == {"$ref"}:
                cases[word] = case["$ref"].removeprefix("#/components/schemas/")
                self._type(cases[word])
                continue
            cases[word] = name + "".join(w[0].upper() + w[1:] for w in re.findall(r"[A-Za-z0-9]+", word))
            if cases[word] in self.schemas or cases[word] in self.contract.types:
                raise ContractError(f"{name}'s {word} case would be {cases[word]}, which is another type's name")
            self._message(cases[word], {**read, "properties": {tag: read["properties"][tag], **read["properties"]}})

    def _case(self, name: str, case: dict[str, Any]) -> dict[str, Any]:
        """A case with everything it holds: one that is a message of its own plus a tag is written as a reference."""
        if "$ref" not in case:
            return case
        ref = case["$ref"].removeprefix("#/components/schemas/")
        if ref not in self.schemas:
            raise ContractError(f"{name}: {case['$ref']} is not in the document")
        base = self.schemas[ref]
        return {**base, **case, "properties": {**base.get("properties", {}), **case.get("properties", {})},
                "required": [*base.get("required", ()), *case.get("required", ())]}

    def _field(self, where: str, name: str, schema: Any, required: bool) -> Field:
        if not re.fullmatch(r"[a-z][A-Za-z0-9_]*", name):
            raise ContractError(f"{where}: is not a lower_case or camelCase name")
        shape, nullable = self._shape(where, schema)
        about = schema if isinstance(schema, dict) else {}
        default = None if nullable or shape.kind == "any" else about.get("default", UNSAID)
        if nullable and about.get("default") is not None:
            # Leaving it out and sending null would be two things, and not every language can say which.
            raise ContractError(f"{where}: defaults to {about['default']!r}, which a reader takes for null")
        return Field(name, shape, _says(about), required, nullable, bool(about.get("deprecated")), default)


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
    mark is a list of them."""
    if "enum" in schema:
        return list(schema.get(FIRST, ()))
    if "const" in schema:
        return [schema["const"]] if schema.get(FIRST) else []
    return [word for part in schema.get("oneOf") or schema.get("anyOf") or () for word in _first(part)]


def _brief(schema: dict[str, Any]) -> str:
    text = str({k: v for k, v in schema.items() if k not in ("title", "description")})
    return text if len(text) <= 120 else text[:117] + "..."
