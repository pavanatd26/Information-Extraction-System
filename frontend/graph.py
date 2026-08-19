import streamlit as st
import networkx as nx
from pyvis.network import Network
import streamlit.components.v1 as components

def render(state):
    st.header("🌐 Knowledge Graph")
    g=state.get("graph")
    if g is None or g.number_of_nodes()==0:
        st.info("No graph data available.")
        return
    st.write(f"Nodes: {g.number_of_nodes()} | Edges: {g.number_of_edges()}")
    net=Network(height="620px",width="100%",directed=True,notebook=False)
    net.barnes_hut()
    for n,d in g.nodes(data=True):
        net.add_node(str(n),label=str(n),title=f"Type: {d.get('type','Unknown')}")
    for u,v,d in g.edges(data=True):
        net.add_edge(str(u),str(v),label=str(d.get("relation","related")))
    path="outputs/graphs/knowledge_graph.html"
    net.save_graph(path)
    components.html(open(path,encoding="utf-8").read(),height=640,scrolling=True)
