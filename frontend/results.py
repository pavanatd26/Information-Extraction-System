import streamlit as st

def render(state):
    st.header("📝 Results Overview")
    if not state.get("text"):
        st.info("Analyze a document first.")
        return
    s=state["summary"]
    st.metric("Characters", state["document"]["characters"])
    cols=st.columns(4)
    for c,(label,key) in zip(cols,[("Entities","entities"),("Relations","relations"),("Events","events"),("Dates","dates")]):
        c.metric(label,s[key])
    st.subheader("Extracted text")
    st.text_area("Document", state["text"], height=250)
