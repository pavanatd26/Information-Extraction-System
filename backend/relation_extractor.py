import re
import pandas as pd

RELATION_PATTERNS = [
    (r"(?P<doctor>Dr\.\s+[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)?)\s+diagnosed\s+(?P<disease>[A-Za-z][A-Za-z -]+?)(?:\s+and|\s+\.|\s+,$)", "diagnosed", "Doctor", "Disease"),
    (r"(?P<doctor>Dr\.\s+[A-Z][A-Za-z]+(?:\s+[A-Za-z]+)?)\s+prescribed\s+(?P<medicine>[A-Za-z][A-Za-z0-9-]+)", "prescribed", "Doctor", "Medicine"),
    (r"(?P<patient>[A-Z][a-z]+\s+[A-Z][a-z]+)\s+was admitted to\s+(?P<hospital>[A-Z][A-Za-z]+ Hospital)", "admitted_to", "Patient", "Hospital"),
    (r"(?P<patient>[A-Z][a-z]+\s+[A-Z][a-z]+)\s+underwent\s+(?P<procedure>[A-Za-z -]+?)(?:\s+on|\s+\.)", "underwent", "Patient", "Procedure"),
]

def extract_relations(text: str, entities: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for pattern, rel, st, ot in RELATION_PATTERNS:
        for m in re.finditer(pattern, text):
            rows.append({
                "Subject": m.group("doctor" if "doctor" in m.groupdict() else "patient"),
                "Relation": rel,
                "Object": m.group("disease" if "disease" in m.groupdict() else
                                   "medicine" if "medicine" in m.groupdict() else
                                   "hospital" if "hospital" in m.groupdict() else "procedure").strip(),
                "Confidence": 0.86,
                "Sentence": m.group(0),
                "Extraction method": "Rule-based",
            })
    # Sentence-level safe pairing for medicine/disease context.
    for sent in text.split("."):
        low = sent.lower()
        if "treated" in low or "treats" in low:
            ds = entities[(entities["Type"]=="Disease") & entities["Sentence"].str.contains(sent.strip(), regex=False, na=False)]
            ms = entities[(entities["Type"]=="Medicine") & entities["Sentence"].str.contains(sent.strip(), regex=False, na=False)]
            for _, d in ds.iterrows():
                for _, m in ms.iterrows():
                    rows.append({
                        "Subject": m["Entity"], "Relation": "treats", "Object": d["Entity"],
                        "Confidence": 0.72, "Sentence": sent.strip(), "Extraction method": "Context rule"
                    })
    return pd.DataFrame(rows, columns=["Subject","Relation","Object","Confidence","Sentence","Extraction method"]).drop_duplicates()
