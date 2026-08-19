from backend.medical_ner import extract_entities
def test_ner():
    df=extract_entities("The patient had pneumonia and was prescribed azithromycin on 12 January 2024.")
    assert "pneumonia" in df["Entity"].str.lower().tolist()
    assert "azithromycin" in df["Entity"].str.lower().tolist()
