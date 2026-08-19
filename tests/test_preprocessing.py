from backend.preprocessing import preprocess
def test_preprocess():
    r=preprocess("Patient was admitted. Treatment started.")
    assert len(r.sentences)==2
    assert "Patient" in r.tokens
