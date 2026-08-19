import json
from pathlib import Path
import streamlit as st

from backend.config import ASSETS_DIR, OUTPUT_DIRS
from backend.report_generator import save_json, save_pdf
from frontend import home, upload, results, entities, relations, events, timeline, graph, dashboard

st.set_page_config(page_title="MediExtract AI", page_icon="🏥", layout="wide")

css_path=ASSETS_DIR/"styles.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

DEFAULT_STATE = {
    "document": {}, "text": "", "sentences": [], "pos": None, "entities": None,
    "relations": None, "events": None, "times": None, "timeline": None,
    "temporal_relations": None, "graph": None, "graph_data": {}, "summary": {}
}
for k,v in DEFAULT_STATE.items():
    if k not in st.session_state:
        st.session_state[k]=v

st.sidebar.title("🏥 MediExtract AI")
page=st.sidebar.radio("Navigation",[
    "🏠 Home","📂 Upload Document","📝 POS Tagging","🏥 Medical Entities","🔗 Relations",
    "⚕️ Clinical Events","📅 Timeline","🌐 Knowledge Graph","📊 Analytics",
    "🔍 Search","📑 Compare Documents","📥 Export","ℹ️ About"
])

state=st.session_state

if page=="🏠 Home": home.render(state)
elif page=="📂 Upload Document": upload.render(state)
elif page=="📝 POS Tagging":
    st.header("📝 POS Tagging")
    if state.get("pos") is None: st.info("Analyze a document first.")
    else:
        st.dataframe(state["pos"],use_container_width=True)
        st.download_button("Download POS CSV",state["pos"].to_csv(index=False),"pos_tags.csv","text/csv")
elif page=="🏥 Medical Entities": entities.render(state)
elif page=="🔗 Relations": relations.render(state)
elif page=="⚕️ Clinical Events": events.render(state)
elif page=="📅 Timeline": timeline.render(state)
elif page=="🌐 Knowledge Graph": graph.render(state)
elif page=="📊 Analytics": dashboard.render(state)
elif page=="🔍 Search":
    st.header("🔍 Global Search")
    q=st.text_input("Search a disease, medicine, person, event, or phrase")
    if q:
        text=state.get("text","")
        matches=[s for s in state.get("sentences",[]) if q.lower() in s.lower()]
        if matches:
            st.subheader("Matching sentences")
            for m in matches: st.write("•",m)
        else: st.info("No matching sentences.")
        for key in ["entities","relations","events"]:
            df=state.get(key)
            if df is not None and not df.empty:
                cols=[c for c in ["Entity","Subject","Object","Event type","Trigger word","Date"] if c in df.columns]
                if cols:
                    mask=df[cols].astype(str).apply(lambda x:x.str.contains(q,case=False,regex=False)).any(axis=1)
                    if mask.any():
                        st.subheader(key.title())
                        st.dataframe(df[mask],use_container_width=True)
elif page=="📑 Compare Documents":
    st.header("📑 Compare Documents")
    st.caption("Upload a second synthetic/de-identified document to compare with the current analysis.")
    second=st.file_uploader("Second document",type=["txt","pdf","docx"],key="compare")
    if second and state.get("text"):
        from backend.document_loader import load_text_from_bytes
        from frontend.upload import analyze
        try:
            text2=load_text_from_bytes(second.getvalue(),second.name)
            other=analyze(text2,second.name)
            a=set(state["entities"]["Normalized"]) if state.get("entities") is not None and not state["entities"].empty else set()
            b=set(other["entities"]["Normalized"]) if not other["entities"].empty else set()
            st.metric("Common normalized entities",len(a & b))
            st.write(sorted(a & b) or "None")
            st.subheader("Document A summary"); st.json(state["summary"])
            st.subheader("Document B summary"); st.json(other["summary"])
        except Exception:
            st.error("Could not process the second document.")
    elif not state.get("text"):
        st.info("Analyze the first document before comparison.")
elif page=="📥 Export":
    st.header("📥 Export Report")
    if not state.get("text"):
        st.info("Analyze a document first.")
    else:
        from utils.helpers import timestamp
        stamp=timestamp()
        json_path=OUTPUT_DIRS["json"]/f"mediextract_{stamp}.json"
        pdf_path=OUTPUT_DIRS["reports"]/f"mediextract_{stamp}.pdf"
        if st.button("Generate JSON + PDF"):
            results={k:state[k] for k in ["document","pos","entities","relations","events","times","timeline","temporal_relations","summary"]}
            save_json(results,json_path); save_pdf(results,pdf_path)
            st.success("Reports generated.")
        if json_path.exists():
            st.download_button("Download JSON",json_path.read_bytes(),json_path.name,"application/json")
        if pdf_path.exists():
            st.download_button("Download PDF",pdf_path.read_bytes(),pdf_path.name,"application/pdf")
elif page=="ℹ️ About":
    st.header("ℹ️ About MediExtract AI")
    st.write("Academic healthcare information extraction and clinical timeline generation system.")
    st.warning("This software is not a medical device and must not be used for diagnosis or treatment decisions.")
    st.markdown("**Extraction methods:** spaCy, rule-based patterns, dateparser, dependency/context-ready modules, and optional future transformer/dataset plugins.")
