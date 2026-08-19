import streamlit as st

def render(state):
    st.markdown('<div class="main-title">MediExtract AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Intelligent Healthcare Information Extraction and Clinical Timeline Generation System</div>', unsafe_allow_html=True)
    st.markdown('<div class="warning">⚠️ Use only publicly available, de-identified, or synthetic clinical text. Do not upload personally identifiable patient information.</div>', unsafe_allow_html=True)
    st.write("")
    cols = st.columns(4)
    cards = [("📝","POS Tagging"),("🏥","Medical NER"),("🔗","Relation Extraction"),("⚕️","Clinical Events"),
             ("📅","Temporal Ordering"),("🌐","Knowledge Graph"),("📊","Analytics"),("📥","Export")]
    for i,(icon,name) in enumerate(cards):
        with cols[i%4]:
            st.markdown(f'<div class="card"><h3>{icon} {name}</h3><div class="small">Modular pipeline component</div></div>', unsafe_allow_html=True)
    s = state.get("summary", {})
    st.subheader("Current analysis")
    m = st.columns(4)
    m[0].metric("Entities", s.get("entities",0))
    m[1].metric("Relations", s.get("relations",0))
    m[2].metric("Events", s.get("events",0))
    m[3].metric("Dates", s.get("dates",0))
    st.info("Start from **Upload Document**, select a synthetic report, or paste your own de-identified clinical text.")
