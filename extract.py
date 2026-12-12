"""Multimodal extraction: text layer + image OCR tokens.

The sample document fixture is embedded (rights-clean, written for
this test). Unsupported modalities abstain instead of fabricating.
No network and no hidden OCR service: image text comes only from
the OCR tokens carried in the document itself.
"""
from provenance import Provenance

SUPPORTED_MODALITIES = ("text", "image", "table")

SAMPLE_DOC = {
    "source": "sample-fixture",
    "pages": [
        {"page": 1, "blocks": [
            {"modality": "text", "bbox": [72, 72, 540, 110],
             "text": "Quarterly field report for the Texoma crew."},
            {"modality": "image", "bbox": [72, 130, 300, 260],
             "ocr_tokens": [
                 {"text": "SHERMAN", "bbox": [80, 140, 180, 165]},
                 {"text": "DEPOT", "bbox": [190, 140, 260, 165]}]},
            {"modality": "table", "bbox": [72, 290, 540, 390],
             "grid": [["Site", "Visits", "Status"],
                      ["Sherman", "12", "open"],
                      ["Denison", "7", "closed"]]},
        ]},
        {"page": 2, "blocks": [
            {"modality": "text", "bbox": [72, 72, 540, 100],
             "text": "Handwritten margin notes follow."},
            {"modality": "handwriting", "bbox": [72, 120, 400, 200],
             "strokes": 42},
        ]},
    ],
}


def extract_block(block, page, source):
    """One block -> element dict, or an abstention for unsupported."""
    modality = block.get("modality")
    if modality not in SUPPORTED_MODALITIES:
        return {"abstained": True, "modality": modality, "page": page,
                "bbox": block.get("bbox"),
                "reason": "unsupported modality: no text fabricated"}
    if modality == "text":
        prov = Provenance(page, block["bbox"], "text", source)
        return {"text": block["text"], "provenance": prov.as_dict()}
    if modality == "image":
        tokens = block.get("ocr_tokens") or []
        if not tokens:
            return {"abstained": True, "modality": "image", "page": page,
                    "bbox": block.get("bbox"),
                    "reason": "image without OCR tokens: abstain"}
        parts = []
        for tok in tokens:
            Provenance(page, tok["bbox"], "image", source)
            parts.append(tok["text"])
        prov = Provenance(page, block["bbox"], "image", source)
        return {"text": " ".join(parts), "provenance": prov.as_dict(),
                "tokens": [t["text"] for t in tokens]}
    raise ValueError("table blocks go through tables.extract_table")
