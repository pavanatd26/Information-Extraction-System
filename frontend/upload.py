import streamlit as st
from backend.document_loader import load_text_from_bytes
from backend.preprocessing import preprocess
from backend.pos_tagger import tag_text
from backend.medical_ner import extract_entities, normalize_entities
from backend.relation_extractor import extract_relations
from backend.event_extractor import extract_events
from backend.temporal_extractor import extract_times, assign_event_dates
from backend.timeline_generator import build_timeline, temporal_relations
from backend.knowledge_graph import build_graph, graph_to_dict
from backend.analytics import summarize

SAMPLE = """John Smith was admitted to City Hospital on 12 January 2024 with fever and chest pain. Dr. Priya diagnosed pneumonia and prescribed azithromycin. The patient underwent a chest X-ray on 15 January 2024. His condition improved and he was discharged on 20 January 2024."""


def analyze(text, filename="Pasted text"):
    prep = preprocess(text)
    pos = tag_text(prep.text)
    entities = normalize_entities(extract_entities(prep.text))
    relations = extract_relations(prep.text, entities)
    events = extract_events(prep.text)
    times = extract_times(prep.text)
    events = assign_event_dates(events, times)
    timeline = build_timeline(events)
    temporal = temporal_relations(timeline)
    graph = build_graph(entities, relations, events)
    summary = summarize(entities, relations, events, times, pos)

    return {
        "document": {
            "filename": filename,
            "characters": len(prep.text),
            "sentences": len(prep.sentences),
            "words": len(prep.tokens),
        },
        "text": prep.text,
        "sentences": prep.sentences,
        "pos": pos,
        "entities": entities,
        "relations": relations,
        "events": events,
        "times": times,
        "timeline": timeline,
        "temporal_relations": temporal,
        "graph": graph,
        "graph_data": graph_to_dict(graph),
        "summary": summary,
    }


def render(state):
    st.header("📂 Upload Document")

    uploaded = st.file_uploader(
        "Upload TXT, PDF, or DOCX",
        type=["txt", "pdf", "docx"],
    )

    col1, col2 = st.columns(2)

    with col1:
        use_sample = st.button("Load synthetic pneumonia demo")

    with col2:
        clear = st.button("Clear")

    text = ""
    filename = "Pasted text"

    if use_sample:
        text = SAMPLE
        st.success("Loaded synthetic demonstration data.")

    elif uploaded:
        try:
            text = load_text_from_bytes(uploaded.getvalue(), uploaded.name)
            filename = uploaded.name
            st.success(f"Loaded {uploaded.name}")
        except Exception:
            st.error(
                "Could not read the document. Check that it is a valid "
                "TXT, PDF, or DOCX file."
            )

    text = st.text_area(
        "Or paste de-identified/synthetic clinical text",
        value=text,
        height=220,
    )

    if clear:
        st.session_state.clear()
        st.rerun()

    if text.strip():
        words = len(text.split())
        chars = len(text)
        sentences = len(preprocess(text).sentences)

        a, b, c = st.columns(3)
        a.metric("Characters", chars)
        b.metric("Sentences", sentences)
        c.metric("Words", words)

        if st.button("🚀 Analyze Document", type="primary"):
            with st.spinner("Running MediExtract AI pipeline..."):
                state.clear()
                state.update(analyze(text, filename))

            st.success(
                "Analysis completed. Use the sidebar modules to inspect results."
            )
    else:
        st.info("Upload a document, load the synthetic demo, or paste text.")
