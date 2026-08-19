from collections import Counter
import pandas as pd

_NLP = None

def _load_spacy():
    global _NLP
    if _NLP is not None:
        return _NLP
    try:
        import spacy
        try:
            _NLP = spacy.load("en_core_web_sm")
        except Exception:
            _NLP = spacy.blank("en")
            _NLP.add_pipe("sentencizer")
    except Exception:
        _NLP = None
    return _NLP

def tag_text(text: str) -> pd.DataFrame:
    nlp = _load_spacy()
    rows = []
    if nlp is not None:
        doc = nlp(text)
        for token in doc:
            rows.append({
                "Token": token.text,
                "Lemma": token.lemma_ or token.text.lower(),
                "POS": token.pos_ or "X",
                "Tag": token.tag_ or "X",
                "Dependency": token.dep_ or "dep",
                "Sentence": token.sent.text if token.is_sent_start is not None else "",
            })
    else:
        import re
        for token in re.findall(r"\b[\w'-]+\b|[^\w\s]", text):
            rows.append({
                "Token": token, "Lemma": token.lower(), "POS": "X",
                "Tag": "X", "Dependency": "dep", "Sentence": ""
            })
    return pd.DataFrame(rows, columns=["Token","Lemma","POS","Tag","Dependency","Sentence"])

def pos_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {"total_tokens": 0, "pos_counts": {}}
    return {"total_tokens": len(df), "pos_counts": Counter(df["POS"]).most_common()}
