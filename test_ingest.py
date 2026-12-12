"""L19 tests: provenance, exact tables, abstention, no fabrication."""
from extract import SAMPLE_DOC, extract_block
from ingest import ingest_document
from provenance import Provenance, provenance_coverage, verify_provenance
from tables import extract_table, table_exact, table_to_records

RESULT = ingest_document(SAMPLE_DOC)
EXPECTED_TABLE = [["Site", "Visits", "Status"],
                  ["Sherman", "12", "open"],
                  ["Denison", "7", "closed"]]


def check(name, cond):
    assert cond, name
    print("PASS " + name)


def main():
    texts = [e for e in RESULT["elements"]
             if e["provenance"]["modality"] == "text"]
    check("text extraction with page bbox provenance",
          texts[0]["text"].startswith("Quarterly field report")
          and texts[0]["provenance"]["page"] == 1
          and texts[0]["provenance"]["bbox"] == [72, 72, 540, 110])
    images = [e for e in RESULT["elements"]
              if e["provenance"]["modality"] == "image"]
    check("image ocr extraction with provenance",
          images[0]["text"] == "SHERMAN DEPOT"
          and images[0]["tokens"] == ["SHERMAN", "DEPOT"]
          and images[0]["provenance"]["page"] == 1)
    check("table extraction exact",
          table_exact(RESULT["tables"][0], EXPECTED_TABLE)
          and table_to_records(RESULT["tables"][0])[0]
          == {"Site": "Sherman", "Visits": "12", "Status": "open"})
    check("provenance coverage complete",
          RESULT["metrics"]["provenance_coverage"] == 1.0
          and verify_provenance(RESULT["elements"])
          and provenance_coverage(RESULT["elements"]) == 1.0)
    check("unsupported modality abstention",
          len(RESULT["abstentions"]) == 1
          and RESULT["abstentions"][0]["modality"] == "handwriting"
          and RESULT["abstentions"][0]["page"] == 2)
    joined = " ".join(e["text"] for e in RESULT["elements"])
    check("no fabricated text for unsupported",
          "handwrit" not in joined.lower().replace(
              "handwritten margin notes follow.", "")
          and all("text" not in a for a in RESULT["abstentions"]))
    try:
        Provenance(1, [10, 10, 5, 20], "text", "x")
        raised = False
    except ValueError:
        raised = True
    no_ocr = extract_block({"modality": "image", "bbox": [0, 0, 9, 9]},
                           1, "x")
    check("provenance bbox validation rejects invalid",
          raised and no_ocr.get("abstained") is True)
    print("ALL TESTS RAN CLEAN")


if __name__ == "__main__":
    main()
