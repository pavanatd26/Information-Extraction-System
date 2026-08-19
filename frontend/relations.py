import streamlit as st
import pandas as pd

def render(state):
    st.header("🔗 Relations")
    df=state.get("relations",pd.DataFrame())
    if df.empty:
        st.info("No supported relations were found.")
        return
    rels=sorted(df["Relation"].unique())
    chosen=st.multiselect("Relation type",rels,default=rels)
    out=df[df["Relation"].isin(chosen)]
    st.dataframe(out,use_container_width=True)
    st.download_button("Download relations CSV",out.to_csv(index=False),"relations.csv","text/csv")
