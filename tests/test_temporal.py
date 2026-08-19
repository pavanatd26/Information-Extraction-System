from backend.temporal_extractor import extract_times
def test_temporal():
    df=extract_times("The test occurred on 12 January 2024.")
    assert not df.empty
