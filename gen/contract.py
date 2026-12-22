"""
Reads a service's contract, the OpenAPI 3.1 document its CI publishes to schemas/, into the few things
every language needs: types, routes and commands. Each writer (golang.py) and the change check
(changes.py) work from what this returns, so only this file knows OpenAPI.

    components/schemas   ids, sets of words and messages, each under its own name
    paths                routes the service serves, named by operationId
    webhooks             commands the service sends, named {object}/{handler}

Only what a route's or command's body or answer holds is read; the rest of the document (FastAPI's
validation errors, say) is nobody's contract. Anything the writers couldn't write faithfully is a
ContractError that names the place, never a guess.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Iterator, Optional, Union

METHODS = ("get", "put", "post", "delete", "patch")
SCALARS = {"string": "text", "integer": "int", "number": "number", "boolean": "bool"}
FORMATS = {"date": "date", "date-time": "time"}   # a string in one of these forms

# What a value has to satisfy beyond its type. No language here checks them; the change check does, so
# that one end doesn't start refusing what the other has already sent.
LIMITS = ("minimum", "exclusiveMinimum", "maximum", "exclusiveMaximum", "multipleOf", "minLength", "maxLength",
          "pattern", "format", "minItems", "maxItems", "uniqueItems", "minProperties", "maxProperties")

# What a field left out reads as in every language here, so the only defaults a contract may have.
EMPTY: dict[str, Any] = {"text": "", "int": 0, "number": 0, "bool": False}


class ContractError(ValueError):
    """The document says something the registry can't write types for."""


@dataclass(frozen=True)
class Shape:
    """What a value looks like. `row` is an object passed on unread, in its service's own words."""

    kind: str                          # text, int, number, bool, date, time, row, list, named
    name: str = ""                     # named: which type
    of: Optional["Shape"] = None       # list: of what
    limits: dict[str, Any] = field(default_factory=dict, compare=False)     # the LIMITS it has


@dataclass(frozen=True)
class Field:
    name: str
    shape: Shape
    says: str
    required: bool                     # always there
    nullable: bool                     # may be null
    deprecated: bool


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


@dataclass(frozen=True)
class Message:
    name: str
    says: str
    fields: dict[str, Field]


Type = Union[Scalar, Words, Message]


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

    def _shape(self, where: str, schema: dict[str, Any]) -> tuple[Shape, bool]:
        """The shape of a schema, and whether it may be null."""
        if "$ref" in schema:
            name = schema["$ref"].removeprefix("#/components/schemas/")
            if name not in self.schemas:
                raise ContractError(f"{where}: {schema['$ref']} is not in the document")
            self._type(name)
            return Shape("named", name, limits=_limits(schema)), False
        if "anyOf" in schema:
            some = [s for s in schema["anyOf"] if s != {"type": "null"}]
            if len(some) != 1:
                raise ContractError(f"{where}: is one of {len(some)} shapes; a message has one")
            return self._shape(where, some[0])[0], len(some) < len(schema["anyOf"])
        kind = schema.get("type")
        if kind == "string" and schema.get("format") in FORMATS:
            return Shape(FORMATS[schema["format"]]), False
        if kind in SCALARS and "enum" not in schema and "const" not in schema:
            return Shape(SCALARS[kind], limits=_limits(schema)), False
        if kind == "array" and "items" in schema:
            of, nullable = self._shape(f"{where}, an item", schema["items"])
            if nullable:
                raise ContractError(f"{where}: an item may be null")
            return Shape("list", of=of, limits=_limits(schema)), False
        if kind == "object" and schema.get("additionalProperties", True) is True and "properties" not in schema:
            return Shape("row", limits=_limits(schema)), False
        raise ContractError(f"{where}: can't write a type for {_brief(schema)}")

    def _type(self, name: str) -> None:
        """Read the named schema into the contract's types, with what it holds."""
        types, schema = self.contract.types, self.schemas[name]
        if name in types:
            return
        if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", name):
            raise ContractError(f"{name}: is not a CamelCase name")
        if "properties" in schema:
            types[name] = message = Message(name, _says(schema), {})   # in before its fields: one may hold it again
            for key, part in schema["properties"].items():
                message.fields[key] = self._field(f"{name}.{key}", key, part, key in schema.get("required", ()))
        elif "enum" in schema:
            words = schema["enum"]
            means = schema.get("x-enum-descriptions", [""] * len(words))
            if schema.get("type") != "string" or len(means) != len(words):
                raise ContractError(f"{name}: is not a set of words, or doesn't say what each of them means")
            types[name] = Words(name, _says(schema), dict(zip(words, means)))
        else:
            shape, nullable = self._shape(name, schema)
            if nullable or shape.kind not in SCALARS.values():
                raise ContractError(f"{name}: is not a plain value, a set of words or a message")
            types[name] = Scalar(name, _says(schema), shape)

    def _field(self, where: str, name: str, schema: dict[str, Any], required: bool) -> Field:
        if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
            raise ContractError(f"{where}: is not a lower_case name")
        shape, nullable = self._shape(where, schema)
        # Left out, a field reads as its type's empty value or as null; a default that is neither is lost.
        default = schema.get("default")
        if not required and not nullable and not (
                shape.kind in EMPTY and type(default) is type(EMPTY[shape.kind]) and default == EMPTY[shape.kind]):
            raise ContractError(f"{where}: may be left out, so it has to be nullable or default to its empty value "
                                f"(its default is {default!r})")
        if nullable and default is not None:
            raise ContractError(f"{where}: defaults to {default!r}, which a reader takes for null")
        return Field(name, shape, _says(schema), required, nullable, bool(schema.get("deprecated")))


def _brief(schema: dict[str, Any]) -> str:
    text = str({k: v for k, v in schema.items() if k not in ("title", "description")})
    return text if len(text) <= 120 else text[:117] + "..."
