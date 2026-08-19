import pandas as pd
from backend.timeline_generator import build_timeline, temporal_relations
def test_timeline():
    e=pd.DataFrame([
      {"Event ID":"E001","Date":"2024-01-01","Event type":"Admission","Trigger word":"admitted","Sentence":"x"},
      {"Event ID":"E002","Date":"2024-01-02","Event type":"Discharge","Trigger word":"discharged","Sentence":"y"},
    ])
    t=build_timeline(e)
    assert list(t["Event ID"])==["E001","E002"]
    assert len(temporal_relations(t))==1
