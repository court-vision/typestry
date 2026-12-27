"""
Rust: a file of the reader's own, `drop_in`, with the calls it makes and the messages they carry (`python -m gen types
<document> --only ... --to api.rs`). A program that is handed over, a command line or a Wasm module, reads a few of a
document's messages, and would build every one of a package's.

What a reader gets is a struct whose fields all have a default, since a program that somebody installed may be older or newer
than the service: a field that isn't there is empty, 0 or None, and one that it doesn't know is stepped over. A set of words
is an enum, and so is a choice between messages, by the field that tells them apart, which is then not in the messages
themselves. Each has an `Unknown` for what the program doesn't know yet. A field that may be null is an Option, and so is one
that, left out, reads as something else than empty. A date or a time is text. What has no type, or is one of several with
nothing to tell them apart, is a serde_json::Value. The events of a stream are an enum by their names, `{event, data}`.

What a reader sends has no defaults, so that nothing is left out unseen. What may be left out isn't sent when it is None.

A message of another contract's that the document hands on is in a module by that contract's name, in the same file: only
those that are handed on, and without what is taken out of them each time. One with fields of its own beside another's has
them all.

Each route is a constant by its name: its method and its path.

An object is read by a macro of the file's own, `reads!`, where serde's derive would do: that one also writes how to read a
message from a list, and a type for its fields' names, which made a Wasm module of a hundred messages a fifth larger.
"""

from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass, field, replace
from typing import Iterable, Iterator, Optional

from gen.contract import Choice, Contract, ContractError, Field, Message, Names, Scalar, Shape, Words, camel
from gen.fields.rust import NAMELESS, OWN, quoted
from gen.typescript import FORMS, first_line

VALUE = "serde_json::Value"
KINDS = {"text": "String", "number": "f64", "bool": "bool", "date": "String", "time": "String", "row": VALUE, "any": VALUE,
         "words": "String", "union": VALUE}
# Which of Rust's whole numbers one is, as schemars says it. Any other service's is an i64.
WHOLE = {"uint": "usize", "int": "isize", **{f"{u}int{size}": f"{u or 'i'}{size}" for u in ("", "u") for size in (8, 16, 32, 64)}}
KEYWORDS = {*"""abstract as async await become box break const continue do dyn else enum extern false final fn for gen if impl in
            let loop macro match mod move mut override priv pub ref return static struct trait true try type typeof unsafe
            unsized use virtual where while yield""".split()}
NEVER = {"self", "super", "crate"}      # not even as r#self
TAKEN = {"Box", "Option", "Result", "Self", "String", "Vec"}        # types of Rust's own, which a file is written with
UNKNOWN = "Unknown", "Unrecognized"     # what an enum has beside the contract's words: the second where they have the first
READ, SENT = "serde::Deserialize", "serde::Serialize"
WIDE = 100
READS = """\
/// How an object is read: each field by its name, the default of one that isn't there, and past one that isn't known.
macro_rules! reads {
    (@word $field:ident) => { stringify!($field) };
    (@word $field:ident $word:literal) => { $word };
    ($name:ident { $($field:ident $(= $word:literal)?),* }) => {
        impl<'de> serde::Deserialize<'de> for $name {
            fn deserialize<D: serde::Deserializer<'de>>(from: D) -> Result<Self, D::Error> {
                struct Object;
                impl<'de> serde::de::Visitor<'de> for Object {
                    type Value = $name;
                    fn expecting(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
                        f.write_str(concat!("an object, ", stringify!($name)))
                    }
                    #[allow(unused_mut)]
                    fn visit_map<A: serde::de::MapAccess<'de>>(self, mut map: A) -> Result<$name, A::Error> {
                        let mut read = $name::default();
                        while let Some(name) = map.next_key::<String>()? {
                            match name.as_str() {
                                $(reads!(@word $field $($word)?) => read.$field = map.next_value()?,)*
                                _ => drop(map.next_value::<serde::de::IgnoredAny>()?),
                            }
                        }
                        Ok(read)
                    }
                }
                from.deserialize_map(Object)
            }
        }
    };
}
""".split("\n")


@dataclass
class Use:
    """How a reader has a type."""

    hows: set[str] = field(default_factory=set)      # READ, SENT
    without: Optional[set[str]] = None               # the fields that are taken out of it each time
    out: set[str] = field(default_factory=set)       # and those that are at least once
    met: set[tuple[str, str]] = field(default_factory=set)      # the fields whose own types are here, by how
    tag: str = ""                                    # the field that tells it apart, in the choice it is a case of
    alone: bool = False                              # it is met outside of one too


def drop_in(contract: Contract, others: dict[str, Contract], shared: bool = True) -> str:
    """`others`: the contracts whose messages this one hands on, by their names."""
    file = _File({**others, contract.service: contract}, contract.service)
    reads = any(READ in use.hows and isinstance(others.get(of, contract).types[name], Message) for (of, name), use in file.uses.items())
    lines = [first_line(contract, shared), "#![allow(clippy::all, dead_code)]", "", *(READS if reads else []), *file.routes(contract), *file.module(contract.service)]
    for document in sorted({document for document, _ in file.uses} - {contract.service}):
        lines += [*_comment(f"Messages of the {others[document].title}, which the {contract.title} hands on."),
                  f"pub mod {_module(document)} {{", *(f"    {line}" if line else "" for line in _trim(file.module(document))), "}", ""]
    return "\n".join([*_trim(lines), ""])


def _trim(lines: list[str]) -> list[str]:
    return lines[:-1] if lines and not lines[-1] else lines


def _module(document: str) -> str:
    if document in KEYWORDS | NEVER:
        raise ContractError(f"Rust: no module may be called {document}, as the document is")
    return document.replace("-", "_")


def _snake(name: str) -> str:
    snake = re.sub(r"\W|^(?=\d)", "_", re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower())
    if not snake.strip("_"):
        raise ContractError(f"Rust: {name!r} is no name for a field")
    return f"{snake}_" if snake in NEVER else f"r#{snake}" if snake in KEYWORDS else snake


def _comment(text: str, indent: str = "") -> list[str]:
    return [f"{indent}/// {line}" for line in textwrap.wrap(text, WIDE - 4 - len(indent), break_on_hyphens=False)]


def _derive(traits: list[str]) -> list[str]:
    said = ", ".join(traits)
    return [f"#[derive({said})]"] if len(said) <= 70 else ["#[derive(", f"    {said},", ")]"]        # as rustfmt has them


def _stop(text: str) -> str:
    return text if not text or text.endswith((".", "?", "!")) else text + "."


class _File:
    def __init__(self, contracts: dict[str, Contract], top: str) -> None:
        self.contracts, self.top = contracts, top
        self.uses: dict[tuple[str, str], Use] = {}
        self.enums: dict[tuple[str, Shape], str] = {}       # a choice with no name of its own -> what it is called here
        self.names = {document: Names("Rust", {name: f"the {document} contract's {name}" for name in contract.types})
                      for document, contract in contracts.items()}
        contract = contracts[top]
        for route in contract.routes:
            self.meet(top, route.takes, SENT, camel(route.name))
            self.meet(top, route.answers, READ, camel(route.name))
        for name in contract.types:         # asked for by name, not by a call
            if (top, name) not in self.uses:
                self.meet(top, Shape("named", name), READ, name)

    # ---- what the reader has, and how ----

    def meet(self, document: str, shape: Optional[Shape], how: str, where: str, tag: str = "", without: Iterable[str] = ()) -> None:
        """`where`: what to call a choice that has no name. `tag`: it is a case of one, by that field."""
        if shape is None:
            return
        if shape.kind == "stream":
            for event, data in zip(shape.words, shape.parts):
                self.meet(document, data, how, f"{where}{camel(event)}")
        elif shape.kind == "row" and shape.name:
            other, name = shape.name.split("/")
            self.meet(other, Shape("named", name), how, name, without=shape.words)
        elif shape.kind == "named":
            self._named(document, shape.name, how, tag, without)
        else:
            if tells := shape.name if shape.kind == "union" else "":
                key = document, _bare(shape)
                if key not in self.enums:
                    self.enums[key] = self.names[document](where, f"what {where} may be")
            for part in shape.inside():
                self.meet(document, part, how, where, tag=tells)

    def _named(self, document: str, name: str, how: str, tag: str, without: Iterable[str]) -> None:
        use, t = self.uses.setdefault((document, name), Use()), self.contracts[document].types[name]
        if name in TAKEN:
            raise ContractError(f"Rust: the {document} contract's {name} would stand for Rust's own, which the file is written with")
        use.without = set(without) if use.without is None else use.without & set(without)
        use.out |= set(without)
        use.alone = use.alone or not tag
        if tag and use.tag not in ("", tag):
            raise ContractError(f"Rust: {name} is told apart by its {use.tag} in one choice, and by its {tag} in another")
        use.tag = use.tag or tag
        if how not in use.hows:
            use.hows.add(how)
            for case in t.cases.values() if isinstance(t, Choice) else ():
                self.meet(document, Shape("named", case), how, case, tag=t.tag)
        for of, _, f in self.fields(document, name):
            for each in sorted(use.hows):       # one that was out until now is in it however the rest is
                if f.name not in use.without and (each, f.name) not in use.met:
                    use.met.add((each, f.name))
                    self.meet(of, f.shape, each, f"{name}{camel(f.name)}")

    def fields(self, document: str, name: str) -> Iterator[tuple[str, str, Field]]:
        """A message's fields, and whose each is: those of another contract's first, if it has some beside its own."""
        t = self.contracts[document].types[name]
        if not isinstance(t, Message):
            return
        if t.over:
            other, over = t.over.name.split("/")
            yield from (one for one in self.fields(other, over) if one[2].name not in (*t.over.words, *t.fields))
        yield from ((document, name, f) for f in t.fields.values())

    def holds(self, document: str, shape: Shape, target: tuple[str, str], seen: set[tuple[str, str]]) -> bool:
        """Whether a value of a shape has one of a type in it, and not only behind a list or a map: Rust has no size for it then."""
        if shape.kind in ("list", "map"):
            return False
        if shape.kind == "row" and shape.name:
            document, name = shape.name.split("/")
            shape = Shape("named", name)
        if shape.kind != "named":
            inside = shape.inside() if shape.kind == "tuple" or shape.name else ()      # with no tag, a union is a Value
            return any(self.holds(document, part, target, seen) for part in inside)
        here = document, shape.name
        if here == target:
            return True
        if here in seen:
            return False
        seen.add(here)
        t = self.contracts[document].types[shape.name]
        cases = [Shape("named", case) for case in t.cases.values()] if isinstance(t, Choice) else []
        return any(self.holds(document, case, target, seen) for case in cases) or any(
            self.holds(of, f.shape, target, seen) for of, _, f in self.fields(*here))

    # ---- what is written ----

    def routes(self, contract: Contract) -> list[str]:
        lines, taken = [], Names("Rust")
        for route in contract.routes:
            const = taken(route.name.upper(), f"{route.method} {route.path}")
            method, path = quoted(route.method), quoted(route.path)
            head, value = f"pub const {const}: (&str, &str) =", f"({method}, {path});"
            lines += _comment(f"{_stop(route.says)}{' Deprecated: it is going away.' if route.deprecated else ''}".strip())
            if len(value) > 63:     # as rustfmt has them
                lines += [f"{head} (", f"    {method},", f"    {path},", ");", ""]
            else:
                lines += [*([f"{head} {value}"] if len(head) + len(value) < WIDE else [head, f"    {value}"]), ""]
        for route in contract.routes:
            if route.answers and route.answers.kind == "stream" and route.answers.parts:
                lines += self._events(contract.service, camel(route.name), route.answers)
        return lines

    def _events(self, document: str, name: str, stream: Shape) -> list[str]:
        enum, body, taken = self.names[document](f"{name}Event", f"the events of {name}"), [], Names("Rust")
        for event, data in zip(stream.words, stream.parts):
            body += [f"    #[serde(rename = {quoted(event)})]", f"    {_variant(taken, enum, event)}({self.type(document, data, document)}),"]
        # serde has no `other` for a tag with its content beside it
        return [*_comment(f"What the stream sends. {NAMELESS}"), f"#[derive(Debug, Clone, PartialEq, {READ})]", '#[serde(tag = "event", content = "data")]',
                f"pub enum {enum} {{", *body, "    /// One that this build doesn't know, as it came.", "    #[serde(untagged)]", f"    {_unknown(taken)}({VALUE}),", "}", ""]

    def module(self, document: str) -> list[str]:
        met = {name: use for (of, name), use in self.uses.items() if of == document}
        lines: list[str] = []
        for t in self.contracts[document].types.values():
            if t.name not in met:
                continue
            use, says = met[t.name], _comment(_stop(t.says))
            if isinstance(t, Scalar):
                lines += [*says, f"pub type {t.name} = {self.type(document, t.shape, document)};", ""]
            elif isinstance(t, Words):
                lines += [*says, *self._enum(t.name, "", [(camel(word), word, means, "") for word, means in t.words.items()], use.hows)]
            elif isinstance(t, Choice):
                variants = [(camel(word), word, "", case) for word, case in t.cases.items()]
                lines += [*says, *self._enum(t.name, f"tag = {quoted(t.tag)}", variants, use.hows)]
            else:
                lines += [*says, *self._struct(document, t.name, use)]
        for (of, shape), name in self.enums.items():
            if of == document:
                variants = [(camel(word), word, "", self.type(document, part, document)) for word, part in zip(shape.words, shape.parts)]
                hows = {how for part in shape.parts for how in self.uses[of, part.name].hows}
                lines += [*_comment(NAMELESS), *self._enum(name, f"tag = {quoted(shape.name)}", variants, hows)]
        return lines

    def _enum(self, name: str, tag: str, variants: list[tuple[str, str, str, str]], hows: set[str]) -> list[str]:
        """`tag`: how serde tells a choice's cases apart. Each variant is its name, its word, what that means, and what it holds."""
        reads, taken, body = READ in hows, Names("Rust"), []
        derives = ["Debug", "Clone", *(["Default"] if reads else []), "PartialEq", *([] if tag else ["Copy", "Eq", "Hash"]), *sorted(hows)]
        for variant, word, means, holds in variants:
            body += [*_comment(_stop(means), "    "), *([] if variant == word else [f"    #[serde(rename = {quoted(word)})]"]),
                     f"    {_variant(taken, name, word)}{f'({holds})' if holds else ''},"]
        if reads:
            body += ["    /// What this build doesn't know, or nothing.", "    #[default]", "    #[serde(other)]", f"    {_unknown(taken)},"]
        return [*_derive(derives), *([f"#[serde({tag})]"] if tag else []), f"pub enum {name} {{", *body, "}", ""]

    def _struct(self, document: str, name: str, use: Use) -> list[str]:
        reads, sends, taken, body, whose, words = READ in use.hows, SENT in use.hows, Names("Rust"), [], (document, name), []
        if sends and use.out - use.without:
            raise ContractError(f"Rust: {name} is sent without {', '.join(sorted(use.out - use.without))} by one call, and is had with it elsewhere")
        for of, message, f in self.fields(document, name):
            if use.tag and f.name == use.tag:
                if use.alone and (sends or len(f.shape.words) > 1):
                    raise ContractError(f"Rust: {name} is a case of a choice by its {f.name}, and is met by itself too, where that would be lost")
                continue
            if f.name in (use.without or ()):
                continue
            if (of, message) != whose:      # which fields/rust.py goes by
                whose = of, message
                body.append(f"    {OWN}" if of == document else f"    // {of}/{message}'s.")
            rust, holds = _snake(f.name), self.type(of, f.shape, document)
            if self.holds(of, f.shape, (document, name), set()):
                holds = f"Box<{holds}>"
            if f.nullable or not f.required and (sends or not f.reads_empty):
                holds = f"Option<{holds}>"
            serde = [f"rename = {quoted(f.name)}"] if sends and rust.removeprefix("r#") != f.name else []
            serde += ['skip_serializing_if = "Option::is_none"'] if sends and not f.required else []
            form = f" ({FORMS[f.shape.kind]})" if f.shape.kind in FORMS else ""
            says = " ".join(filter(None, (_stop(f"{f.says}{form}".strip()), f.left_out, "Deprecated: it is going away." if f.deprecated else "")))
            body += [*_comment(says, "    "), *([f"    #[serde({', '.join(serde)})]"] if serde else []), f"    pub {taken(rust, f'{name}.{f.name}')}: {holds},"]
            words.append(rust if rust == f.name else f"{rust} = {quoted(f.name)}")
        derives = ["Debug", "Clone", *(["Default"] if reads else []), "PartialEq", *([SENT] if sends else [])]
        return [*_derive(derives), *([f"pub struct {name} {{", *body, "}"] if body else [f"pub struct {name} {{}}"]),
                *(self._reads(name, words) if reads else []), ""]

    def _reads(self, name: str, words: list[str]) -> list[str]:
        if len(said := f"reads! {{ {name} {{ {', '.join(words)} }} }}") <= WIDE:
            return [said]
        lines = [""]
        for word in words:
            lines += [""] if lines[-1] and len(lines[-1]) + len(word) > WIDE - 10 else []
            lines[-1] += f"{' ' if lines[-1] else ''}{word}{'' if word is words[-1] else ','}"
        return [f"reads! {{ {name} {{", *(f"    {line}" for line in lines), "} }"]

    def type(self, document: str, shape: Shape, here: str) -> str:
        """The type of a shape of one contract's, as the module of another names it."""
        if shape.kind == "row" and shape.name:
            document, name = shape.name.split("/")
            rust = self._path(document, name, here)
        elif shape.kind == "named":
            rust = self._path(document, shape.name, here)
        elif shape.kind == "union" and shape.name:
            rust = self._path(document, self.enums[document, _bare(shape)], here)
        elif shape.kind == "list":
            rust = f"Vec<{self.type(document, shape.of, here)}>"
        elif shape.kind == "map":
            rust = f"std::collections::BTreeMap<{'i64' if shape.whole else 'String'}, {self.type(document, shape.of, here)}>"
        elif shape.kind == "tuple":
            rust = f"({', '.join(self.type(document, part, here) for part in shape.parts)}{',' if len(shape.parts) == 1 else ''})"
        elif shape.kind == "int":
            rust = WHOLE.get(shape.limits.get("format", ""), "i64")
        elif shape.kind == "words" and not all(isinstance(word, str) for word in shape.words):
            rust = VALUE
        else:
            rust = KINDS[shape.kind]
        return f"Option<{rust}>" if shape.nullable else rust

    def _path(self, document: str, name: str, here: str) -> str:
        if document == here:
            return name
        return f"{'' if here == self.top else 'super::'}{'' if document == self.top else f'{_module(document)}::'}{name}"


def _variant(taken: Names, enum: str, word: str) -> str:
    """What an enum calls its variant for a word."""
    variant = camel(word)
    if not variant[:1].isalpha():
        raise ContractError(f"Rust: {enum}'s {word!r} is no name for a variant")
    return taken("Self_" if variant == "Self" else variant, word)


def _unknown(taken: Names) -> str:
    """What to call the variant for what a build doesn't know, beside those that an enum has."""
    return taken(next((name for name in UNKNOWN if name not in taken.taken), UNKNOWN[-1]), "what a build doesn't know")


def _bare(shape: Shape) -> Shape:
    return replace(shape, nullable=False)
