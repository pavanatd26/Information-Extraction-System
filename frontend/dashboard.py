import streamlit as st
import pandas as pd
import plotly.express as px

def render(state):
    st.header("📊 Analytics Dashboard")
    s=state.get("summary",{})
    c=st.columns(4)
    c[0].metric("Entities",s.get("entities",0)); c[1].metric("Relations",s.get("relations",0))
    c[2].metric("Events",s.get("events",0)); c[3].metric("Dates",s.get("dates",0))
    for title,key in [("Entity distribution","entity_counts"),("Relation distribution","relation_counts"),("Event distribution","event_counts"),("POS distribution","pos_counts")]:
        data=s.get(key,{})
        if data:
            df=pd.DataFrame({"Category":list(data.keys()),"Count":list(data.values())})
            fig=px.bar(df,x="Category",y="Count",title=title)
            st.plotly_chart(fig,use_container_width=True)
