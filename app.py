import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Withdrawal & Peak Attraction Engine", layout="wide")
st.title("💔➡️🧲 Withdrawal & Peak Attraction Engine")
st.caption("Push-Pull loop, Trust Break, aur Chaser Withdrawal ke baad Girl's Mind & Value Realization Simulator.")

st.header("1️⃣ Scenario Parameters (Past se Present tak)")

col1, col2 = st.columns(2)

with col1:
    trust_break = st.slider("Past Trust Break / Dukh ki Shiddat (1-10)", 1, 10, 8)
    past_effort = st.slider("Larke ne pehle kitni koshish / pyaar dikhaya (1-10)", 1, 10, 9)
    distance_gap = st.slider("Doori (Gaon/Gap) ka Asar (1-10)", 1, 10, 7)

with col2:
    girl_oscillation = st.slider("Larki ka Push-Pull (Ignore vs Paas) (1-10)", 1, 10, 8)
    boy_chase = st.slider("Wapsi ke baad Larke ki Chase Intensity (1-10)", 1, 10, 9)
    withdrawal_strength = st.slider("Ab Larke ka Ignore / Withdrawal (1-10)", 1, 10, 8)

genuine_move = st.checkbox("✅ Larka sach mein self-respect ke liye peeche hat raha hai (koi fake game nahi)", value=True)

if st.button("🔮 Simulate Girl's Emotions & Peak Attraction", type="primary"):

    st.divider()
    st.header("2️⃣ Girl's Mind: Emotional Timeline after Withdrawal")

    # Time stages (Weeks/Days)
    stages = ["Stage 1:\nEgo / Confusion", "Stage 2:\nUnease / Checking", 
              "Stage 3:\nMemory Replay", "Stage 4:\nPEAK VALUE / ATTRACT", 
              "Stage 5:\nAction / Pull ya Let Go"]

    # Emotional Intensity Calculation
    base_pull = (past_effort * 0.4) + (withdrawal_strength * 0.35) + (distance_gap * 0.25)
    ego_resistance = (trust_break * 0.5) + (girl_oscillation * 0.5)

    emotions = [
        max(1, 10 - ego_resistance * 0.5),                 # Stage 1: Ego high, emotional pull low
        min(10, base_pull * 0.6 + 1),                      # Stage 2: Unease rising
        min(10, base_pull * 0.85 + 1),                     # Stage 3: Nostalgia/Memory hits
        min(10, base_pull * 1.15),                         # Stage 4: Peak Attraction (Insane Point)
        min(10, (base_pull * 0.9) - (ego_resistance * 0.2)) # Stage 5: Either reaches out or ego wins
    ]

    # Plot
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(stages, emotions, marker='o', linewidth=3, color='crimson')
    ax.fill_between(range(len(stages)), emotions, alpha=0.2, color='pink')
    ax.set_ylim(0, 11)
    ax.set_ylabel("Emotional Pull / Value Realization (1-10)")
    ax.set_title("Emotional Curve: Ignore hone ke baad Larki ke Dil/Dimagh ka Safar")
    ax.grid(True, linestyle='--', alpha=0.5)
    st.pyplot(fig)

    peak_score = round(emotions[3], 1)
    st.metric("🔥 Peak Attraction / Insane Point Score", f"{peak_score}/10")

    # Stage-by-stage detailed psychology
    st.subheader("🧠 Stage-wise Mind Analysis")

    st.info(f"**Stage 1 (Ego & Denial):** Larki sochegi 'Thoda naraaz hai, maine pehle bhi ignore kiya tha to wapas aaya tha.' Trust break ({trust_break}/10) ki wajah se uska ego shield abhi strong hai.")

    st.warning(f"**Stage 2 (Unease & Hyper-Awareness):** Jab larka consistently ignore karega, to uska dimagh 'Availability Loss' notice karega. Woh chupke se check karegi ke woh kahan hai, kiske saath hai. Ye phase {round(emotions[1],1)}/10 tak pahunchta hai.")

    st.info(f"**Stage 3 (Memory Replay & Nostalgia):** Kyunki larke ne past mein {past_effort}/10 effort dikhaya tha, ab jab woh door hai to dimagh negative bhool kar uski sacchi koshish yaad karta hai. 'Kya maine usay galat samjha?' wala thought aata hai.")

    if peak_score >= 8:
        st.success(f"🔥 **Stage 4 (PEAK ATTRACTION — Insane Point {peak_score}/10):** Yahan Scarcity (kami), Respect (usne self-respect dikhaya), aur Fear of Loss ek saath hit karte hain. Larki ko ehsaas hota hai ke *'Yeh sach mein mujhe bahut chahta tha, aur ab shayad main isay kho rahi hoon.'* Yahi wo point hai jahan value aur attraction apne peak par hoti hai.")
    else:
        st.warning(f"⚠️ **Stage 4 (Peak Point weak hai — {peak_score}/10):** Kyunki trust break ya push-pull zyada hai, ya past effort kam tha, isliye larki ke ego/defense ne attraction ko block kar diya hai. Yahan ignore karne se woh aur door ho sakti hai.")

    st.warning(f"**Stage 5 (Final Action):** Peak ke baad do raste hain — ya to woh khud **ek chota sa positive signal / reach-out** karegi (agar ego kam hai), ya phir apni past hurt ({trust_break}/10) ki wajah se **mazeed chup / cold** ho jayegi.")

    # Reality / Guidance Box
    st.subheader("⚖️ Reality Check: Kya Yeh Sahi Kadam Hai?")
    if not genuine_move:
        st.error("🚨 **Manipulation Alert:** Agar aap sirf usay trigger karne ke liye ignore kar rahe hain, to yeh backfire karega. Larkiyan mixed games jaldi pakad leti hain. Withdrawal tabhi kaam karta hai jab aap waqai apni energy wapas apni life mein lagate hain.")
    else:
        st.success("✅ **Healthy Withdrawal:** Aapne koshish ki, respect ke sath peeche hate. Ab aapki duty hai ke aap **consistent rahein apne ignore/space mein** — na 2 din baad wapas jump karein. Asli attraction tabhi 'emerge' hoti hai jab gap real ho.")

    # Summary Table
    df_sum = pd.DataFrame({
        "Element": ["Trust Break (Past Hurt)", "Past Effort", "Distance Effect", "Push-Pull Loop", "Withdrawal Power"],
        "Score": [f"{trust_break}/10", f"{past_effort}/10", f"{distance_gap}/10", f"{girl_oscillation}/10", f"{withdrawal_strength}/10"]
    })
    st.dataframe(df_sum, use_container_width=True)
