"""
A contract is only ever text. The job that writes one runs whatever its service installed, and the one that has the registry's
key turns it into code that others install. So nothing a document says, at any place in it, may come out as code.
"""

import ast
import copy
import io
import re
import tokenize
from collections import Counter

import pytest

from conftest import DOCUMENT, body, ref
from gen import rust
from gen.contract import ContractError, read
from gen.generate import WRITERS
from gen.python import _docstring
from gen.typescript import calls, drop_in
from gen.uses import QUIET

# Ends whatever a language may have it in, and then would do something
ENDS = ('"""\n', '"', "'''\n", "'", "`", "*/", "\n", "\r", "\\\n", "\x0c", "\x85", "\u2028", ")", "}", "]", ";")
CODE = "".join(f"{end} RUN.this(); {end}\\" for end in ENDS)
DOCTORED = [CODE, f"ok{CODE}", *(f"ok{end} RUN.this(); {end}" for end in ENDS), 'ok\\", RUN.this(), \\"']

RICH = copy.deepcopy(DOCUMENT)
RICH["paths"]["/places"] = {"get": {
    "operationId": "place", "description": "Where it went.", "deprecated": True, "responses": {"200": body(ref("Place"))}}}
RICH["components"]["schemas"] |= {
    "Place": {"description": "One of two.", "discriminator": {"propertyName": "do", "mapping": {"add": ref("Add")["$ref"], "drop": ref("Drop")["$ref"]}},
              "oneOf": [ref("Add"), ref("Drop")]},
    "Add": {"type": "object", "required": ["do", "slot"], "properties": {
        "do": {"type": "string", "const": "add"}, "slot": {"type": "string", "default": "BE", "description": "Which."}}},
    "Drop": {"type": "object", "required": ["do"], "properties": {
        "do": {"type": "string", "const": "drop"}, "note": {"type": "string", "default": "none", "deprecated": True},
        "days": {"type": "object", "additionalProperties": {"type": "integer"}}, "class": {"type": "string"}}}}
ASKED = copy.deepcopy(RICH)         # Go writes nothing of a route with a query
ASKED["paths"]["/places"]["get"]["parameters"] = [
    {"in": "query", "name": "slot", "description": "Which.", "schema": {"type": "string", "default": "BE"}}]


def places(part, at=()):
    """Every text in a document, by the way to it. A key's way ends in None."""
    for key, value in part.items() if isinstance(part, dict) else enumerate(part):
        if isinstance(part, dict):
            yield (*at, key, None)
        if isinstance(value, str):
            yield (*at, key)
        elif isinstance(value, (dict, list)):
            yield from places(value, (*at, key))


def doctored(document, at, text):
    document = copy.deepcopy(document)
    part = document
    *way, last = at[:-1] if at[-1] is None else at
    for key in way:
        part = part[key]
    if at[-1] is None:
        items = [(text if key == last else key, value) for key, value in part.items()]
        part.clear()
        part.update(items)
    else:
        part[last] = text
    return document


def runs(language, code):
    """Whether some of it is outside a comment and a string."""
    if language == "python":
        ast.parse(code)
        tokens = [t.string for t in tokenize.generate_tokens(io.StringIO(code).readline)]
        return any(a.endswith("RUN") and b == "." for a, b in zip(tokens, tokens[1:]))
    line = r"//[^\n]*" if language in ("go", "rust") else "//[^\\n\\r\\u2028\\u2029]*"        # a comment ends at more in TypeScript
    return bool(re.search(r"RUN\s*\.", re.sub(QUIET.pattern.replace(r"//[^\n]*", line), " ", code, flags=re.S)))


def written(document):
    """What each writer makes of it: the writer, the language and the code."""
    contract = read("desk", document)
    for language, writer in WRITERS.items():
        try:
            yield language, language, writer.write(contract)
        except ContractError:
            pass
    yield "drop_in", "typescript", drop_in(contract, shared=True)
    yield "calls", "typescript", calls(contract, "@/api", shared=True)
    try:
        yield "rust", "rust", rust.drop_in(contract, {})
    except ContractError:
        pass


def test_this_would_see_it():
    assert all(runs(language, 'x = "a"\nRUN.this()\n') and not runs(language, 'x = "RUN.this()"\n') for language in (*WRITERS, "rust"))


@pytest.mark.parametrize("text", DOCTORED, ids=range(len(DOCTORED)))
def test_nothing_a_document_says_comes_out_as_code(text):
    came_out = Counter()
    asked = [at for at in places(ASKED) if "parameters" in at and at[-2:] not in (("in", None), ("name", None))]    # it needs those two
    for document, at in [(RICH, at) for at in places(RICH)] + [(ASKED, at) for at in asked]:
        try:
            for writer, language, code in written(doctored(document, at, text)):
                assert not runs(language, code), (writer, at)
                came_out[writer] += 1
        except ContractError:
            continue
    assert came_out.keys() == {*WRITERS, "drop_in", "calls", "rust"} and min(came_out.values()) > 20, came_out


@pytest.mark.parametrize("text", ['""{}\\u', '{}"""', '"""{}"', "{}\\", '\\"{} \\N{{x}} "" "'])
def test_a_docstring_says_what_the_document_does(text):
    """However long it is, so wherever its lines are cut."""
    for long in range(1, 240):
        said = text.format("a" * long)
        assert "".join(ast.literal_eval("\n".join(_docstring(said))).split()) == "".join(said.split()), long
