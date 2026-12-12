"""Ingest a multimodal document with full provenance."""
import json

from extract import SAMPLE_DOC, extract_block
from provenance import provenance_coverage, verify_provenance
from tables import extract_table, table_to_records

CONFIG = {"title": "Multimodal ingestion Ladder L19"}


def ingest_document(doc):
    elements, tables, abstentions = [], [], []
    for page in doc["pages"]:
        for block in page["blocks"]:
            if block.get("modality") == "table":
                table = extract_table(block, page["page"], doc["source"])
                tables.append(table)
                elements.append({
                    "text": " | ".join(table["header"]),
                    "provenance": table["provenance"]})
                continue
            result = extract_block(block, page["page"], doc["source"])
            if result.get("abstained"):
                abstentions.append(result)
            else:
                elements.append(result)
    return {
        "source": doc["source"],
        "elements": elements,
        "tables": tables,
        "records": [r for t in tables for r in table_to_records(t)],
        "abstentions": abstentions,
        "metrics": {
            "elements": len(elements),
            "tables": len(tables),
            "abstentions": len(abstentions),
            "provenance_coverage": provenance_coverage(elements),
            "provenance_verified": verify_provenance(elements),
            "network": "none",
        },
    }


if __name__ == "__main__":
    print(json.dumps(ingest_document(SAMPLE_DOC), indent=2, sort_keys=True))
