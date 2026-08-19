import networkx as nx

def build_graph(entities, relations, events=None):
    g = nx.DiGraph()
    if entities is not None and not entities.empty:
        for _, e in entities.iterrows():
            g.add_node(e["Entity"], type=e["Type"], source=e["Source"])
    if relations is not None and not relations.empty:
        for _, r in relations.iterrows():
            g.add_edge(r["Subject"], r["Object"], relation=r["Relation"], confidence=float(r["Confidence"]))
    if events is not None and not events.empty:
        for _, e in events.iterrows():
            node = f"{e['Event ID']}: {e['Event type']}"
            g.add_node(node, type="Event")
    return g

def graph_to_dict(g):
    return {
        "nodes": [{"id": n, **d} for n,d in g.nodes(data=True)],
        "edges": [{"source": u, "target": v, **d} for u,v,d in g.edges(data=True)]
    }
