# Generated from schemas/sqlmate.json by python -m gen. Do not edit.
"""The contract of the SQLMate API. Visual queries over a database, and the results that a user saves"""

from __future__ import annotations

from typing import Any, Literal, NotRequired, TypedDict

from typestry import Route

type StatusKind = Literal[
    "success",
    "error",
    "warning",
]


class SchemaTable(TypedDict):
    """A table that a query may read."""

    table: str
    columns: list[SchemaColumn]


class SchemaColumn(TypedDict):
    name: str
    type: str


class SaveTableRequest(TypedDict):
    """A name, and the visual query to save under it: what POST /query was asked, not the SQL it answered."""

    table_name: str
    # Left out, it reads as [].
    query_params: NotRequired[list[QueryParams]]
    options: NotRequired[QueryOptions | None]


class QueryParams(TypedDict):
    """One table of the query, and what is asked of it."""

    table: str
    attributes: list[QueryAttribute]
    constraints: NotRequired[list[QueryConstraint] | None]
    group_by: NotRequired[list[str] | None]
    aggregations: NotRequired[list[QueryAggregation] | None]


class QueryAttribute(TypedDict):
    attribute: str
    alias: NotRequired[str]


class QueryConstraint(TypedDict):
    attribute: str
    operator: str
    value: str


class QueryAggregation(TypedDict):
    attribute: str
    type: str


class QueryOptions(TypedDict):
    limit: NotRequired[int | None]
    order_by: NotRequired[list[QueryOrder] | None]


class QueryOrder(TypedDict):
    # Left out, it sorts by a column of the result
    table_name: NotRequired[str]
    attribute: str
    sort: str


class SaveTableResponse(TypedDict):
    details: StatusResponse


class StatusResponse(TypedDict):
    status: StatusKind
    message: str | None
    code: int | None


class DeleteTableRequest(TypedDict):
    table_names: list[str]


class DeleteTableResponse(TypedDict):
    details: StatusResponse
    deleted_tables: list[str] | None


class GetTablesResponse(TypedDict):
    details: StatusResponse
    tables: list[UserTable] | None


class UserTable(TypedDict):
    """A result that its owner saved, with the `table` and `columns` that a query reads it by."""

    table: str
    columns: list[SchemaColumn]
    # The name its owner gave it
    table_name: str
    # When it was saved, in UTC (RFC 3339)
    created_at: str | None


class GetTableDataResponse(TypedDict):
    status: StatusResponse
    table: Table | None


class Table(TypedDict):
    # The SQL that was run
    query: str
    # When, in UTC
    created_at: str | None
    columns: list[str]
    rows: list[list[Any]]


class QueryRequest(TypedDict):
    query_params: list[QueryParams]
    options: NotRequired[QueryOptions | None]


class QueryResponse(TypedDict):
    status: StatusResponse
    table: Table | None


class GetTableDataQuery(TypedDict):
    """What may follow the ? of GET /users/get_table_data"""

    table_name: str


GET_SCHEMA: Route[None, list[SchemaTable]] = Route(
    "get_schema", "GET", "/schema", None, list[SchemaTable])

SAVE_TABLE: Route[SaveTableRequest, SaveTableResponse] = Route(
    "save_table", "POST", "/users/save_table", SaveTableRequest, SaveTableResponse)

DROP_TABLE: Route[DeleteTableRequest, DeleteTableResponse] = Route(
    "drop_table", "POST", "/users/delete_table", DeleteTableRequest, DeleteTableResponse)

GET_TABLES: Route[None, GetTablesResponse] = Route(
    "get_tables", "GET", "/users/get_tables", None, GetTablesResponse)

GET_TABLE_DATA: Route[None, GetTableDataResponse, GetTableDataQuery] = Route(
    "get_table_data", "GET", "/users/get_table_data", None, GetTableDataResponse, GetTableDataQuery)

RUN_QUERY: Route[QueryRequest, QueryResponse] = Route(
    "run_query", "POST", "/query", QueryRequest, QueryResponse)
