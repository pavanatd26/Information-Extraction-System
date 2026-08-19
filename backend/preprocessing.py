import re
from dataclasses import dataclass

@dataclass
class PreprocessedText:
    text: str
    sentences: list[str]
    tokens: list[str]

def normalize_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def sentence_segment(text: str) -> list[str]:
    text = normalize_text(text)
    if not text:
        return []
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])|\n+", text)
    return [p.strip() for p in parts if p.strip()]

def tokenize(text: str) -> list[str]:
    return re.findall(r"\b[A-Za-z][A-Za-z0-9'/-]*\b|\d+(?:[./-]\d+)*|[^\w\s]", text)

def preprocess(text: str) -> PreprocessedText:
    cleaned = normalize_text(text)
    return PreprocessedText(cleaned, sentence_segment(cleaned), tokenize(cleaned))
