import streamlit as st
import pandas as pd

def render(state):
    st.header("⚕️ Clinical Events")
    df=state.get("events",pd.DataFrame())
    if df.empty:
        st.info("No supported clinical events were found.")
        return
    st.dataframe(df,use_container_width=True)
    st.download_button("Download events CSV",df.to_csv(index=False),"events.csv","text/csv")
