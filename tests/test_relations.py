from backend.medical_ner import extract_entities
from backend.relation_extractor import extract_relations
def test_relations():
    t="Dr. Priya diagnosed pneumonia and prescribed azithromycin."
    e=extract_entities(t)
    r=extract_relations(t,e)
    assert "diagnosed" in r["Relation"].tolist()
