import streamlit as st
import pandas as pd

def render(state):
    st.header("🏥 Medical Entities")
    df=state.get("entities",pd.DataFrame())
    if df.empty:
        st.info("No entities found. Analyze a document first.")
        return
    types=sorted(df["Type"].unique())
    chosen=st.multiselect("Entity type",types,default=types)
    q=st.text_input("Search entity")
    out=df[df["Type"].isin(chosen)].copy()
    if q:
        out=out[out["Entity"].str.contains(q,case=False,regex=False)]
    st.dataframe(out,use_container_width=True)
    st.download_button("Download entities CSV",out.to_csv(index=False),"entities.csv","text/csv")
    st.subheader("Annotated text")
    text=state["text"]
    # Safe display: use Streamlit's text representation rather than injecting arbitrary HTML.
    st.caption("Entity spans are listed above; raw text is shown below to avoid unsafe arbitrary HTML injection.")
    st.text(text)
