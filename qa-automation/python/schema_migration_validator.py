#!/usr/bin/env python3
"""
Database schema migration validator.

Connects to two database environments (e.g. staging vs production), reflects
their schemas via SQLAlchemy, and diffs tables/columns/indexes to catch
drift introduced by incomplete or out-of-order migrations.

Usage:
    python schema_validator.py <source_db_url> <target_db_url>
"""

import sys
from sqlalchemy import create_engine, inspect


def get_schema_snapshot(db_url: str) -> dict:
    """Return a dict describing tables, columns, and indexes for a database."""
    engine = create_engine(db_url)
    inspector = inspect(engine)
    snapshot = {}
    for table_name in inspector.get_table_names():
        columns = {col["name"]: str(col["type"]) for col in inspector.get_columns(table_name)}
        indexes = {idx["name"]: tuple(idx["column_names"]) for idx in inspector.get_indexes(table_name)}
        snapshot[table_name] = {"columns": columns, "indexes": indexes}
    return snapshot


def diff_schemas(source: dict, target: dict) -> list:
    """Compare two schema snapshots, returning a list of human-readable issues."""
    issues = []

    source_tables = set(source)
    target_tables = set(target)

    for missing_table in source_tables - target_tables:
        issues.append(f"Table '{missing_table}' missing in target")

    for table in source_tables & target_tables:
        src_cols = source[table]["columns"]
        tgt_cols = target[table]["columns"]

        for col, col_type in src_cols.items():
            if col not in tgt_cols:
                issues.append(f"Table '{table}': column '{col}' missing in target")
            elif tgt_cols[col] != col_type:
                issues.append(
                    f"Table '{table}': column '{col}' type mismatch "
                    f"(source={col_type}, target={tgt_cols[col]})"
                )

        src_idx = source[table]["indexes"]
        tgt_idx = target[table]["indexes"]

        for idx_name, idx_cols in src_idx.items():
            if idx_name not in tgt_idx:
                issues.append(f"Table '{table}': index '{idx_name}' {idx_cols} missing in target")
            elif tgt_idx[idx_name] != idx_cols:
                issues.append(
                    f"Table '{table}': index '{idx_name}' column mismatch "
                    f"(source={idx_cols}, target={tgt_idx[idx_name]})"
                )

    return issues


def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <source_db_url> <target_db_url>")
        sys.exit(1)

    source_url, target_url = sys.argv[1], sys.argv[2]

    print("Reflecting source schema...")
    source_schema = get_schema_snapshot(source_url)

    print("Reflecting target schema...")
    target_schema = get_schema_snapshot(target_url)

    issues = diff_schemas(source_schema, target_schema)

    if not issues:
        print("Schemas are in sync. No migration drift detected.")
        return

    print(f"Found {len(issues)} schema discrepancies:")
    for issue in issues:
        print(f"  - {issue}")

    # Non-zero exit code signals failure for CI pipelines
    sys.exit(1)


if __name__ == "__main__":
    main()
