// Generated from schemas/sqlmate.json by python -m gen. Do not edit.

/** The contract of the SQLMate API. Visual queries over a database, and the results that a user saves */

export type StatusKind =
  | "success"
  | "error"
  | "warning";

/** A table that a query may read. */
export interface SchemaTable {
  table: string;
  columns: SchemaColumn[];
}

export interface SchemaColumn {
  name: string;
  type: string;
}

/** A name, and the visual query to save under it: what POST /query was asked, not the SQL it answered. */
export interface SaveTableRequest {
  table_name: string;
  /** Left out, it reads as []. */
  query_params?: QueryParams[];
  options?: QueryOptions | null;
}

/** One table of the query, and what is asked of it. */
export interface QueryParams {
  table: string;
  attributes: QueryAttribute[];
  constraints?: QueryConstraint[] | null;
  group_by?: string[] | null;
  aggregations?: QueryAggregation[] | null;
}

export interface QueryAttribute {
  attribute: string;
  alias?: string;
}

export interface QueryConstraint {
  attribute: string;
  operator: string;
  value: string;
}

export interface QueryAggregation {
  attribute: string;
  type: string;
}

export interface QueryOptions {
  limit?: number | null;
  order_by?: QueryOrder[] | null;
}

export interface QueryOrder {
  /** Left out, it sorts by a column of the result */
  table_name?: string;
  attribute: string;
  sort: string;
}

export interface SaveTableResponse {
  details: StatusResponse;
}

export interface StatusResponse {
  status: StatusKind;
  message: string | null;
  code: number | null;
}

export interface DeleteTableRequest {
  table_names: string[];
}

export interface DeleteTableResponse {
  details: StatusResponse;
  deleted_tables: string[] | null;
}

export interface GetTablesResponse {
  details: StatusResponse;
  tables: UserTable[] | null;
}

/** A result that its owner saved, with the `table` and `columns` that a query reads it by. */
export interface UserTable {
  table: string;
  columns: SchemaColumn[];
  /** The name its owner gave it */
  table_name: string;
  /** When it was saved, in UTC (RFC 3339) */
  created_at: string | null;
}

export interface GetTableDataResponse {
  status: StatusResponse;
  table: Table | null;
}

export interface Table {
  /** The SQL that was run */
  query: string;
  /** When, in UTC */
  created_at: string | null;
  columns: string[];
  rows: unknown[][];
}

export interface QueryRequest {
  query_params: QueryParams[];
  options?: QueryOptions | null;
}

export interface QueryResponse {
  status: StatusResponse;
  table: Table | null;
}
