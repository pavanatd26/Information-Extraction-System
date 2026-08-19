import re
from dataclasses import dataclass
import pandas as pd

PATTERNS = {
    "Date": [
        r"\b\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b",
        r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b",
        r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b",
    ],
    "Disease": [
        r"\bpneumonia\b", r"\bdiabetes(?: mellitus)?\b", r"\bhypertension\b",
        r"\bcancer\b", r"\bfracture\b", r"\bmyocardial infarction\b",
        r"\basthma\b", r"\binfection\b", r"\bsepsis\b",
    ],
    "Medicine": [
        r"\bazithromycin\b", r"\bmetformin\b", r"\binsulin\b",
        r"\bparacetamol\b", r"\bamoxicillin\b", r"\baspirin\b",
    ],
    "Symptom": [
        r"\bfever\b", r"\bchest pain\b", r"\bcough\b", r"\bfatigue\b",
        r"\bpain\b", r"\bshortness of breath\b", r"\bnausea\b",
    ],
    "Procedure": [
        r"\bchest X-ray\b", r"\bx-ray\b", r"\bMRI\b", r"\bCT scan\b",
        r"\bsurgery\b", r"\bsurgical repair\b", r"\bbiopsy\b",
        r"\blaboratory test\b", r"\bblood test\b",
    ],
    "Hospital": [r"\b[A-Z][A-Za-z]+ Hospital\b", r"\bHospital\b"],
    "Doctor": [r"\bDr\.\s+[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)?\b", r"\bDoctor\s+[A-Z][A-Za-z]+\b"],
    "Gene": [r"\b[A-Z]{2,6}[0-9]{0,2}\b"],
    "Age": [r"\b\d{1,3}\s*(?:years? old|year-old|yrs? old)\b"],
}

def _sentence_for(text, start, end):
    left = max(text.rfind(".", 0, start), text.rfind("!", 0, start), text.rfind("?", 0, start))
    right_candidates = [x for x in (text.find(".", end), text.find("!", end), text.find("?", end)) if x >= 0]
    right = min(right_candidates) if right_candidates else len(text)
    return text[left+1:right+1].strip()

def _model_entities(text):
    try:
        import spacy
        try:
            nlp = spacy.load("en_core_web_sm")
        except Exception:
            return []
        doc = nlp(text)
        allowed = {"PERSON":"Patient", "ORG":"Organization", "GPE":"Location",
                   "DATE":"Date", "CARDINAL":"Age", "PRODUCT":"Medicine"}
        return [{
            "Entity": e.text, "Type": allowed.get(e.label_, e.label_),
            "Start": e.start_char, "End": e.end_char,
            "Sentence": e.sent.text, "Confidence": 0.70, "Source": "spaCy"
        } for e in doc.ents]
    except Exception:
        return []

def extract_entities(text: str) -> pd.DataFrame:
    candidates = _model_entities(text)
    for etype, patterns in PATTERNS.items():
        for pattern in patterns:
            for m in re.finditer(pattern, text, flags=re.I):
                candidates.append({
                    "Entity": m.group(0),
                    "Type": etype,
                    "Start": m.start(),
                    "End": m.end(),
                    "Sentence": _sentence_for(text, m.start(), m.end()),
                    "Confidence": 0.88 if etype in {"Date","Medicine","Disease","Procedure"} else 0.78,
                    "Source": "Rule-based",
                })
    if not candidates:
        return pd.DataFrame(columns=["Entity","Normalized","Type","Start","End","Sentence","Confidence","Source"])
    df = pd.DataFrame(candidates)
    df["Normalized"] = df["Entity"].str.lower().str.replace(r"\s+", " ", regex=True).str.strip()
    df = df.sort_values(["Start","End","Confidence"], ascending=[True, False, False])
    # Keep the highest-confidence label for identical spans.
    df = df.drop_duplicates(subset=["Start","End"], keep="first").reset_index(drop=True)
    return df[["Entity","Normalized","Type","Start","End","Sentence","Confidence","Source"]]

def normalize_entities(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df.copy()
    out = df.copy()
    out["Normalized"] = (
        out["Normalized"].str.lower().str.replace(r"\bmi\b", "myocardial infarction", regex=True)
    )
    return out.drop_duplicates(subset=["Normalized","Type"]).reset_index(drop=True)
