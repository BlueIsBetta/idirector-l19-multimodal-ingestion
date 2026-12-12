"""Exact table extraction from a cell grid with provenance."""
from provenance import Provenance


def extract_table(block, page, source):
    """Return rows exactly as in the grid; never invent cells."""
    grid = block["grid"]
    rows = [[str(cell) for cell in row] for row in grid]
    width = len(rows[0]) if rows else 0
    if any(len(row) != width for row in rows):
        raise ValueError("ragged table grid")
    prov = Provenance(page, block["bbox"], "table", source)
    return {"rows": rows, "header": rows[0] if rows else [],
            "provenance": prov.as_dict()}


def table_to_records(table):
    header, body = table["header"], table["rows"][1:]
    return [dict(zip(header, row)) for row in body]


def table_exact(table, expected_rows):
    return table["rows"] == [[str(c) for c in row]
                              for row in expected_rows]
