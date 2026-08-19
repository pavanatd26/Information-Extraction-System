import re
import pandas as pd

EVENTS = [
    ("Admission", r"\b(admitted|admission)\b"),
    ("Diagnosis", r"\b(diagnosed|diagnosis)\b"),
    ("Medication", r"\b(prescribed|prescription|medication|started)\b"),
    ("Laboratory Test", r"\b(laboratory test|blood test|tested)\b"),
    ("Medical Imaging", r"\b(chest X-ray|x-ray|MRI|CT scan|imaging)\b"),
    ("Surgery", r"\b(surgery|surgical repair|operated)\b"),
    ("Treatment", r"\b(treatment|treated)\b"),
    ("Follow-up", r"\b(follow-up|follow up)\b"),
    ("Recovery", r"\b(improved|recovered|recovery)\b"),
    ("Discharge", r"\b(discharged|discharge)\b"),
    ("Complication", r"\b(complication|complicated)\b"),
    ("Death", r"\b(died|death|deceased)\b"),
]

def extract_events(text: str) -> pd.DataFrame:
    rows = []
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        for event_type, pattern in EVENTS:
            m = re.search(pattern, sentence, flags=re.I)
            if m:
                rows.append({
                    "Event ID": f"E{len(rows)+1:03d}",
                    "Event type": event_type,
                    "Trigger word": m.group(1),
                    "Participants": "",
                    "Date": "",
                    "Sentence": sentence.strip(),
                    "Confidence": 0.82,
                    "Extraction method": "Rule-based",
                })
    return pd.DataFrame(rows, columns=["Event ID","Event type","Trigger word","Participants","Date","Sentence","Confidence","Extraction method"])
