import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Attraction & Timing Engine", layout="centered")
st.title("🧭 Connection & Attraction Timing Engine")
st.caption("Distance ko magnet banane aur sahi waqt par kadam uthane ka behavioral framework.")

st.header("1️⃣ Situation Parameters Set Karein")

# --- Inputs ---
col1, col2 = st.columns(2)

with col1:
    distance = st.slider("Current Distance / Gap (1=Close, 10=Bohot door)", 1, 10, 6)
    vibe = st.slider("Mutual Connection / Feel (1-10)", 1, 10, 7)
    values = st.slider("Values / Thinking Match (1-10)", 1, 10, 7)

with col2:
    balance = st.slider("Communication Balance (1=Aap zyada peeche, 5=Barabar, 10=Woh zyada)", 1, 10, 6)
    self_calm = st.slider("Aapka Calm / Self-Control (1-10)", 1, 10, 6)
    consistency = st.slider("Past Consistency / Warmth (1-10)", 1, 10, 6)

current_phase = st.selectbox("Abhi ka Overall Phase kya lagta hai?", [
    "Q1 — Accumulation (Distance / Observation / Base building)",
    "Q2 — Testing / Push-Pull (Mixed signals / Confusion)",
    "Q3 — Distribution (Clarity / Warmth / Direction)",
    "Q4 — Decision (Continuation ya Reversal)"
])

if st.button("🚀 Strategy & Timing Nikalein", type="primary"):

    st.divider()
    st.header("2️⃣ Core Diagnosis: Distance vs Attraction")

    # 1. Fractal Push-Pull Loop
    st.subheader("🔁 Fractal Pattern (Aapke Beech Ka Loop)")
    if distance >= 6 and balance > 5:
        st.warning("📌 **Over-Push Loop:** Distance zyada hai aur initiation aapki taraf zyada hai. Ismein agar aap aur push karenge, to 'pursuer-distancer' fractal banega jismein doosra aur peeche hat sakta hai.")
        loop_advice = "Abhi direct chase kam karein; space ko natural rehne dein taake attraction ki value badhe."
    elif distance >= 6 and balance <= 5:
        st.info("📌 **Magnetic Gap:** Distance hai lekin dono taraf se balance thik hai. Yeh gap attraction ko build karne ke liye achha hai — bas low-pressure touchpoints maintain karein.")
        loop_advice = "Chote, meaningful aur non-needy touchpoints se bridge banayein."
    elif distance <= 4 and vibe >= 7:
        st.success("📌 **Close & Warm Zone:** Distance kam hai aur vibe strong hai. Yahan slow aur steady progression sabse behtar hai.")
        loop_advice = "Shared moments aur light curiosity se comfort ko deepen karein."
    else:
        st.info("📌 **Neutral / Building Phase:** Pattern abhi ban raha hai. Consistency aur calm energy sabse zaroori hai.")
        loop_advice = "Apni energy ko stable rakhein aur mixed signals se bachein."

    # 2. Emergence & Butterfly Effect (How to attract)
    st.subheader("🦋 High-Leverage Attraction Moves (Butterfly Effect)")
    st.write("Bare dramatic moves ke bajaye yeh chote local rules sabse zyada asar dikhayenge:")

    if self_calm < 6:
        st.error("🔴 **Calm Energy Pehle:** Aapka self-control abhi kam hai (overthinking/urgency). Attraction calm & grounded energy se emerge hoti hai. Pehle apni urgency ko control karein.")
    
    if balance > 6:
        st.write("• **Initiation Balance:** Kuch din/baatein unki taraf se aane dein. Har baar pehla message aap na karein.")
    else:
        st.write("• **Low-Pressure Hooks:** Koi bhi direct demand/validation maange bina, halka aur interesting topic/context share karein.")

    st.write("• **Self-Organization (Space):** Apni life, goals aur calm vibe ko visible rakhein — yeh bina kisi forcing ke attraction ko naturally emerge karne deta hai.")
    st.write("• **Values Mirroring:** Unki thinking/values ke sath genuine interest dikhayein, sirf approval ke liye nahi.")

    # 3. Timing: Kab Kadam Uthana Hai (Quarterly Logic)
    st.subheader("⏳ Kab Aage Kadam Uthana Hai? (Timing Signal)")

    if current_phase.startswith("Q1"):
        signal = "🟡 HOLD / OBSERVE"
        timing_text = "Abhi **Q1 (Accumulation)** hai: Distance aur base building ka waqt. Bara emotional ya direct move abhi jaldbazi hogi. Chote positive interactions se trust build karein."
    elif current_phase.startswith("Q2"):
        signal = "🔴 WAIT & CALIBRATE"
        timing_text = "Abhi **Q2 (Testing/Manipulation phase)** hai: Mixed signals ya confusion ho sakti hai. Is waqt direct kadam uthana ya proof maangna nuksan de sakta hai. Calm reh kar pattern dekhein."
    elif current_phase.startswith("Q3"):
        signal = "🟢 GREEN — STEP FORWARD"
        timing_text = "Abhi **Q3 (Distribution/Clarity)** hai: Yeh clarity aur direction ka phase hai. Agar warmth/consistency theek hai, to ek clear, respectful aur low-pressure step (meet/invite ya honest interest show) lene ka sahi waqt hai."
    else:
        signal = "🟠 DECIDE / BOUNDARY"
        timing_text = "Abhi **Q4 (Decision)** hai: Trend continue ya reverse hone ka phase. Agar green signals mil rahe hain to clear step lein; agar mixed hain to respectfully boundary/space dein."

    st.metric("Timing Signal", signal)
    st.info(timing_text)

    # 4. Action Plan & Scorecard
    st.subheader("📋 Practical Action Plan")
    st.write(f"**Loop Rule:** {loop_advice}")
    if distance >= 6:
        st.write("• **Distance Management:** Roz ke heavy texts ki jagah 2–3 high-quality, light interactions rakhein.")
    if vibe >= 7:
        st.write("• **Mutual Feel Leverage:** Kyunki connection feel ho raha hai, isliye genuine curiosity aur shared humor par focus karein, pressure par nahi.")
    if values >= 7:
        st.write("• **Deep Alignment:** Thinking/values match hain — in par subtle respect dikhayein taake connection unique lage.")
    st.write("• **Golden Timing Rule:** Jab calm ho, balance barabar lage, aur Q3/Q4 clear green de — tab **ek clear, confident aur respectful kadam** uthayein. Q1/Q2 mein space aur observation zyada powerful hai.")

    # Summary Table
    summary = pd.DataFrame({
        "Factor": ["Distance", "Mutual Vibe", "Balance (Aap vs Woh)", "Self Calm", "Values Match"],
        "Score": [f"{distance}/10", f"{vibe}/10", f"{balance}/10", f"{self_calm}/10", f"{values}/10"]
    })
    st.dataframe(summary, use_container_width=True)
