import streamlit as st
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")
st.title("🧠 Behavioral Fractal Engine — MVP")
st.caption("Team communication patterns se emergence aur self-organization ko decode karein.")

@st.cache_data
def load_data():
    data = {
        "sender": ["Ali", "Ali", "Sara", "Sara", "Usman", "Usman", "Hina", "Hina", "Bilal", "Bilal"],
        "receiver": ["Sara", "Usman", "Ali", "Hina", "Ali", "Sara", "Usman", "Bilal", "Sara", "Hina"],
        "message_count": [15, 5, 12, 8, 4, 10, 6, 20, 3, 7],
        "avg_response_time_min": [5, 45, 8, 20, 60, 15, 30, 4, 90, 25]
    }
    return pd.DataFrame(data)

df = load_data()

st.header("🕸️ Informal Network (Emergence)")
G = nx.from_pandas_edgelist(df, "sender", "receiver", edge_attr=True, create_using=nx.DiGraph())

col1, col2 = st.columns([2, 1])
with col1:
    fig, ax = plt.subplots(figsize=(8, 6))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue",
            width=[d['message_count']/5 for _,_,d in G.edges(data=True)], ax=ax)
    st.pyplot(fig)
with col2:
    st.metric("Total Nodes", G.number_of_nodes())
    st.metric("Total Edges", G.number_of_edges())
    st.metric("Network Density", round(nx.density(G), 2))

st.header("📊 Fractal Behavior Mapping — Key Influencers")
centrality = nx.betweenness_centrality(G)
influence_df = pd.DataFrame(list(centrality.items()), columns=["Person", "Betweenness Centrality"])
influence_df = influence_df.sort_values(by="Betweenness Centrality", ascending=False).reset_index(drop=True)
st.dataframe(influence_df, use_container_width=True)

st.header("🦋 Butterfly Effect — Response Time Sensitivity")
slow_edges = df[df["avg_response_time_min"] > 30]
st.write("Yeh connections jahan response time zyada hai (potential bottlenecks):")
st.dataframe(slow_edges, use_container_width=True)

st.header("🔄 Self-Organization — Hidden Cliques")
undirected_G = G.to_undirected()
cliques = list(nx.find_cliques(undirected_G))
st.write("Detected informal groups (cliques):")
for i, clique in enumerate(cliques):
    if len(clique) > 1:
        st.write(f"Group {i+1}: {', '.join(clique)}")
