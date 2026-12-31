import streamlit as st
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import io

st.set_page_config(layout="wide", page_title="Behavioral Fractal Engine")
st.title("🧠 Behavioral Fractal Engine")
st.caption("Team Network, Emergence, Mind & Human Values Analysis")

# --- Sidebar: Data Input ---
st.sidebar.header("📥 Apna Data Dalein")

# Default Sample Data
default_data = {
    "sender": ["Ali", "Ali", "Sara", "Sara", "Usman", "Usman", "Hina", "Hina", "Bilal", "Bilal"],
    "receiver": ["Sara", "Usman", "Ali", "Hina", "Ali", "Sara", "Usman", "Bilal", "Sara", "Hina"],
    "message_count": [15, 5, 12, 8, 4, 10, 6, 20, 3, 7],
    "response_time_min": [5, 45, 8, 20, 60, 15, 30, 4, 90, 25],
    "trust_score": [8, 4, 9, 6, 3, 7, 5, 9, 2, 6], # 1-10 Human Value (Trust)
    "stress_level": [3, 7, 2, 5, 8, 4, 6, 2, 9, 5] # 1-10 Mind State (Stress)
}

uploaded_file = st.sidebar.file_uploader("CSV Upload Karein (Optional)", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.DataFrame(default_data)

# --- Manual Entry Form ---
with st.sidebar.expander("➕ Naya Interaction Add Karein"):
    with st.form("add_row"):
        s = st.text_input("Sender (Bhejne wala)")
        r = st.text_input("Receiver (Lene wala)")
        mc = st.number_input("Messages", min_value=1, value=5)
        rt = st.number_input("Response Time (min)", min_value=1, value=10)
        tr = st.slider("Trust (1-10)", 1, 10, 5)
        st_lvl = st.slider("Stress (1-10)", 1, 10, 5)
        submitted = st.form_submit_button("Add Karo")
        if submitted and s and r:
            new_row = pd.DataFrame([[s, r, mc, rt, tr, st_lvl]], columns=df.columns)
            df = pd.concat([df, new_row], ignore_index=True)
            st.sidebar.success(f"{s} -> {r} add ho gaya! (Download/CSV ke liye niche dekhein)")

st.sidebar.download_button("📥 Current Data CSV Download", df.to_csv(index=False), "behavior_data.csv", "text/csv")

# --- Graph Build ---
G = nx.from_pandas_edgelist(df, "sender", "receiver", edge_attr=True, create_using=nx.DiGraph())

tab1, tab2, tab3 = st.tabs(["🕸️ Network & Emergence", "🧠 Mind & Values", "🦋 Action & Butterfly Effect"])

# --- TAB 1: Network ---
with tab1:
    st.header("Informal Network (Emergence)")
    col1, col2 = st.columns([2, 1])
    with col1:
        fig, ax = plt.subplots(figsize=(8, 5))
        pos = nx.spring_layout(G, seed=42)
        nx.draw(G, pos, with_labels=True, node_size=2200, node_color="skyblue",
                width=[max(1, d['message_count']/4) for _,_,d in G.edges(data=True)], ax=ax)
        st.pyplot(fig)
    with col2:
        st.metric("Total Log", G.number_of_nodes())
        st.metric("Total Connections", G.number_of_edges())
        st.metric("Network Density", round(nx.density(G), 2))

    st.subheader("Key Influencers (Bridge Log)")
    centrality = nx.betweenness_centrality(G)
    inf_df = pd.DataFrame(list(centrality.items()), columns=["Person", "Influence Score"]).sort_values("Influence Score", ascending=False)
    st.dataframe(inf_df, use_container_width=True)

    st.subheader("Hidden Groups (Self-Organization)")
    cliques = list(nx.find_cliques(G.to_undirected()))
    for i, c in enumerate(cliques):
        if len(c) > 1:
            st.write(f"**Group {i+1}:** {', '.join(c)}")

# --- TAB 2: Mind & Values ---
with tab2:
    st.header("🧠 Human Values & Mind Analysis")
    st.write("Har bande ka average Trust, Stress aur Response Time:")

    # Aggregate per person
    senders = df.groupby("sender").agg(
        Avg_Trust=("trust_score", "mean"),
        Avg_Stress=("stress_level", "mean"),
        Avg_Response_Time=("response_time_min", "mean"),
        Messages_Sent=("message_count", "sum")
    ).reset_index().rename(columns={"sender": "Person"})

    st.dataframe(senders, use_container_width=True)

    st.subheader("Behavioral Insights")
    for _, row in senders.iterrows():
        person = row["Person"]
        if row["Avg_Stress"] >= 7 and row["Avg_Response_Time"] >= 30:
            st.error(f"🔴 **{person}:** High Stress + Slow Response. Mind overloaded ya disengaged ho sakta hai.")
        elif row["Avg_Trust"] >= 7 and row["Messages_Sent"] >= 15:
            st.success(f"🟢 **{person}:** High Trust + Active. Yeh team ka core anchor hai.")
        elif row["Avg_Trust"] <= 4:
            st.warning(f"🟡 **{person}:** Low Trust score. Iski communication aur values ko samajhne ki zaroorat hai.")

# --- TAB 3: Action ---
with tab3:
    st.header("🦋 Butterfly Effect — Kahan Intervention Karein?")
    bottlenecks = df[(df["response_time_min"] > 30) | (df["trust_score"] < 5)]
    st.write("Yeh connections weak hain (High delay ya Low trust):")
    st.dataframe(bottlenecks, use_container_width=True)

    st.subheader("💡 Recommendations")
    if not bottlenecks.empty:
        for _, b in bottlenecks.iterrows():
            st.info(f"**{b['sender']} ➔ {b['receiver']}:** Response time {b['response_time_min']} min aur Trust {b['trust_score']}/10 hai. Agar sirf is ek link ko improve kiya jaye, to poori team ka flow behtar ho sakta hai.")
    else:
        st.success("Koi bara bottleneck nahi mila. Team healthy hai!")
