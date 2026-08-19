import pandas as pd

def build_timeline(events: pd.DataFrame) -> pd.DataFrame:
    if events.empty:
        return pd.DataFrame(columns=["Event ID","Date","Event type","Trigger word","Sentence"])
    out = events.copy()
    out["_sort"] = pd.to_datetime(out["Date"], errors="coerce")
    out = out.sort_values(["_sort","Event ID"], na_position="last").drop(columns=["_sort"])
    return out.reset_index(drop=True)

def temporal_relations(timeline: pd.DataFrame) -> pd.DataFrame:
    rows = []
    if timeline.empty:
        return pd.DataFrame(columns=["Before","Relation","After","Evidence"])
    known = timeline[timeline["Date"].astype(str).str.len() > 0].copy()
    for i in range(len(known)-1):
        a, b = known.iloc[i], known.iloc[i+1]
        rows.append({"Before": a["Event ID"], "Relation":"BEFORE", "After":b["Event ID"],
                     "Evidence":f"{a['Date']} precedes {b['Date']}"})
    return pd.DataFrame(rows, columns=["Before","Relation","After","Evidence"])
