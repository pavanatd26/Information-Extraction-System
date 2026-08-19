import re
import dateparser
import pandas as pd
from datetime import datetime

PATTERNS = [
    r"\b\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b",
    r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b",
    r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b",
    r"\b(?:today|yesterday|tomorrow|last week|next week|two weeks later|after three days|during treatment)\b",
]

def extract_times(text: str) -> pd.DataFrame:
    rows = []
    for pattern in PATTERNS:
        for m in re.finditer(pattern, text, flags=re.I):
            parsed = dateparser.parse(m.group(0), settings={"PREFER_DATES_FROM": "past"})
            rows.append({
                "Expression": m.group(0),
                "Start": m.start(),
                "End": m.end(),
                "Normalized date": parsed.date().isoformat() if parsed else "",
                "Sentence": text[max(0,text.rfind(".",0,m.start())+1): text.find(".",m.end())+1 if text.find(".",m.end())>=0 else len(text)].strip(),
                "Confidence": 0.90 if parsed else 0.65,
                "Extraction method": "dateparser/rule"
            })
    return pd.DataFrame(rows, columns=["Expression","Start","End","Normalized date","Sentence","Confidence","Extraction method"]).drop_duplicates()

def assign_event_dates(events: pd.DataFrame, times: pd.DataFrame) -> pd.DataFrame:
    out = events.copy()
    if out.empty or times.empty:
        return out
    for i, row in out.iterrows():
        candidates = times[times["Sentence"].str.contains(row["Sentence"][:60], regex=False, na=False)]
        if not candidates.empty:
            out.at[i, "Date"] = candidates.iloc[0]["Normalized date"]
    return out
