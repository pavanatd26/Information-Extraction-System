import streamlit as st
import pandas as pd
import plotly.express as px

def render(state):
    st.header("📅 Clinical Timeline")
    df=state.get("timeline",pd.DataFrame()).copy()
    if df.empty:
        st.info("No timeline events were found.")
        return
    st.dataframe(df,use_container_width=True)
    known=df[df["Date"].astype(str).str.len()>0].copy()
    if not known.empty:
        known["Date"]=pd.to_datetime(known["Date"],errors="coerce")
        known=known.dropna(subset=["Date"])
        if not known.empty:
            fig=px.scatter(known,x="Date",y="Event type",hover_data=["Trigger word","Sentence"],title="Clinical event timeline")
            fig.update_traces(marker_size=16)
            st.plotly_chart(fig,use_container_width=True)
    tr=state.get("temporal_relations",pd.DataFrame())
    if not tr.empty:
        st.subheader("Temporal relations")
        st.dataframe(tr,use_container_width=True)
