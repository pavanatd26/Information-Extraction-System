from backend.event_extractor import extract_events
def test_events():
    df=extract_events("The patient was admitted and later discharged.")
    assert set(["Admission","Discharge"]).issubset(set(df["Event type"]))
