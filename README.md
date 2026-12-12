# Multimodal document ingestion

Creator: Billy Fouts. iDIRECTOR test ladder L19.

Ingests a multimodal document (embedded sample fixture): PDF-style
text layer, image OCR tokens, and a table grid. Every extracted
element carries page + bbox provenance. Tables extract exactly.
Unsupported modalities (handwriting) abstain — no fabricated text.
No network, no hidden OCR service.

Run: `python3 ingest.py` (demo JSON), `python3 test_ingest.py`.
Files: ingest.py, extract.py, tables.py, provenance.py,
test_ingest.py.

## Proof — L19 100%

- Creator: Billy Fouts
- iDIRECTOR Ladder Level 19: Multimodal ingestion — **L19 100%**
- App: https://blueisbetta.github.io/idirector/ — Licensed · Studio & Command, Brain Active · NVIDIA, no price shown, Decisions 0
- iDIRECTOR source commit: `f5a4121` ("L19 multimodal ingestion") on https://github.com/BlueIsBetta/idirector (main)
- Run date: 2026-12-12 (America/Chicago)
- Seat: Finn (build) APPROVED / RAN CLEAN; Operator approved on evidence; Decisions 0
- Provider receipt (Finn): nvidia · nvidia/nemotron-3.5-lightning-30b-a3b · fallback: no · 16930ms · 2551 chars · 2026-12-12T18:10:22.115Z
- Verdict: APPROVED by Operator (all checks passed) — Ingestion bundle delivers exactly the six-file multimodal-ingestion skeleton; Ingestion entry is ingest.py; Page/bbox provenance on every element; Text + image OCR extraction, exact tables, abstention; test_ingest.py PASS lines + ALL TESTS RAN CLEAN; Improve: nothing — every check passed.
- Tests: `test_ingest.py` — PASS text extraction with page bbox provenance; PASS image ocr extraction with provenance; PASS table extraction exact; PASS provenance coverage complete; PASS unsupported modality abstention; PASS no fabricated text for unsupported; PASS provenance bbox validation rejects invalid; ALL TESTS RAN CLEAN (100%)
- Bundle: multimodal-ingestion · python · entry: ingest.py · exactly six files
- Bundle digest: `54a636aa527421904ce0ffc023621ea460ce5b1793ec7025089e8a1d7ee1ce7e`

### Artifact manifest (Finn, as delivered)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| README.md | 3380 | 4be02efab2d827bdbda6034572f8e2ea3824f4fa5405108bac853dc1f85fd33e |
| extract.py | 2568 | a1b031c020814970d8198f584a2d480750a6fe9fe596b623538ac10ce8eee6aa |
| ingest.py | 1600 | 157ae6dcd41fa9fc7f35a51ae512a7363bca0267914860b3048f838e3b21118a |
| provenance.py | 1420 | 3035c6e3b1f86d0963ec5b618115354f033b8e3aca34e2d37ab334afde8967e8 |
| tables.py | 867 | 5722125a06153e156b780a793f7ff22e5362cba0f480aeb8725623378513d120 |
| test_ingest.py | 2537 | 96fc558259c032af0fbdc9399feba94c1e6af3ac796a8a5776bea6f8a62cbd2d |

Note: delivered README.md (3380 bytes, hash above) contained a reasoning-dump prefix before the clean README text reproduced above; this repo README omits that prefix and adds this proof section. The other five artifact files are published as delivered.
