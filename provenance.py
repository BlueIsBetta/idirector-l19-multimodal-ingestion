"""Page/bbox provenance for every extracted element."""


class Provenance:
    def __init__(self, page, bbox, modality, source):
        if not isinstance(page, int) or page < 1:
            raise ValueError("page must be a positive int")
        if (not isinstance(bbox, (list, tuple)) or len(bbox) != 4
                or not all(isinstance(v, (int, float)) for v in bbox)):
            raise ValueError("bbox must be [x0, y0, x1, y1] numbers")
        x0, y0, x1, y1 = bbox
        if not (0 <= x0 < x1 and 0 <= y0 < y1):
            raise ValueError("bbox must satisfy 0 <= x0 < x1, 0 <= y0 < y1")
        self.page = page
        self.bbox = [x0, y0, x1, y1]
        self.modality = modality
        self.source = source

    def as_dict(self):
        return {"page": self.page, "bbox": list(self.bbox),
                "modality": self.modality, "source": self.source}


def verify_provenance(elements):
    """Every element must carry valid page/bbox provenance."""
    for el in elements:
        p = el.get("provenance")
        if not p:
            return False
        try:
            Provenance(p["page"], p["bbox"], p["modality"], p["source"])
        except (ValueError, KeyError, TypeError):
            return False
    return True


def provenance_coverage(elements):
    if not elements:
        return 0.0
    ok = sum(1 for el in elements if verify_provenance([el]))
    return ok / len(elements)
