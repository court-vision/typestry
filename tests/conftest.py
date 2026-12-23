import atexit
import copy
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

# The tests' own registry (typestry.toml here), which gen/ is to have before anything imports it, and its Python package.
os.environ["TYPESTRY_HOME"] = str(Path(__file__).resolve().parent)

from gen import generate  # noqa: E402
from gen.documents import DOCUMENTS, Document  # noqa: E402

INSTALLED = Path(tempfile.mkdtemp())
atexit.register(shutil.rmtree, INSTALLED)
generate.generate(INSTALLED)
sys.path.insert(0, str(INSTALLED / "python"))

KEPT, LIVE = Document({"a": "go", "b": "typescript"}, kept=True), Document({"c": "python"}, kept=False)
EVERY = DOCUMENTS["desk"]      # in every language


def ref(name, **more):
    return {"$ref": f"#/components/schemas/{name}", **more}


def maybe(schema, **more):
    return {"anyOf": [schema, {"type": "null"}], **more}


def body(schema):
    return {"required": True, "content": {"application/json": {"schema": schema}}}


DOCUMENT = {
    "openapi": "3.1.0",
    "info": {"title": "Acme desk", "version": "1", "description": "What the desk serves"},
    "webhooks": {"Pickup/cancel": {"post": {
        "description": "Call it off.", "operationId": "pickup_cancel",
        "requestBody": body(ref("CancelPickup")), "responses": {"200": body(ref("Answer"))}}}},
    "paths": {"/pickups/{pickup_id}/cancel": {"post": {
        "description": "Cancel the row.", "operationId": "cancel_pickup",
        "requestBody": body(ref("CancelPickup")),
        "responses": {"200": body(ref("Answer")), "422": body(ref("HTTPValidationError"))}}}},
    "components": {"schemas": {
        "TeamId": {"type": "integer", "exclusiveMinimum": 0, "description": "a team someone saved"},
        "EspnPlayerId": {"type": "integer", "exclusiveMinimum": 0, "description": "a player in ESPN's numbering"},
        "Outcome": {"type": "string", "enum": ["cancelled", "not_found"], "description": "What happened",
                    "x-enum-descriptions": ["it was pending", "no such pickup"]},
        "CancelPickup": {"type": "object", "description": "Call a pickup off", "required": ["team_id"], "properties": {
            "team_id": ref("TeamId", description="the team the caller owns"),
            "add_player_id": maybe(ref("EspnPlayerId")),
            "quiet": {"type": "boolean", "default": False}}},
        "Answer": {"type": "object", "required": ["outcome", "days"], "properties": {
            "outcome": ref("Outcome"),
            "pickup": maybe({"type": "object", "additionalProperties": True}, description="the row, passed on unread"),
            "due_at": maybe({"type": "string", "format": "date-time"}),
            "days": {"type": "array", "items": {"type": "string", "format": "date"}},
            "why": maybe(ref("Answer"))}},
        "HTTPValidationError": {"type": "object", "properties": {"detail": {"oneOf": ["nothing we write"]}}},
    }},
}


@pytest.fixture
def document():
    return copy.deepcopy(DOCUMENT)


@pytest.fixture
def table(monkeypatch):
    """Has a document read by others, or by another rule, than typestry.toml says."""
    return lambda service, document: monkeypatch.setitem(DOCUMENTS, service, document)
