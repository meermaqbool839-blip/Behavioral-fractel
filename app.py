import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Attraction & Future Engine", layout="wide", page_icon="🧲")

# --- Custom CSS for Modern UI ---
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #f5f5f5;
    }
    .hero-box {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 18px;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(0,0,0,0.35);
    }
    .hero-title {
        font-size: 1.8rem;
        font-weight: 800;
        background: linear-gradient(90deg, #ff7eb3, #ff758c, #7afcff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 4px;
    }
    .hero-sub {
        color: #cfd8dc;
        font-size: 0.95rem;
    }
    .card {
        background: rgba(255, 255, 255, 0.05);
        border-left: 5px solid #7afcff;
        border-radius: 12px;
        padding: 16px;
        margin: 10px 0;
        box-shadow: 0 4px 18px rgba(0,0,0,0.25);
    }
    .card-danger { border-left-color: #ff4b5c; }
    .card-warn { border-left-color: #ffb703; }
    .card-success { border-left-color: #38ef7d; }
    .badge {
        display: inline-block;
        padding: 5px 12px;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.82rem;
        margin-right: 6px;
    }
    .badge-red { background: rgba(255, 75, 92, 0.2); color: #ff8a95; border: 1px solid #ff4b5c; }
    .badge-green { background: rgba(56, 239, 125, 0.2); color: #7dffb2; border: 1px solid #38ef7d; }
    .badge-yellow { background: rgba(255, 183, 3, 0.2); color: #ffd166; border: 1px solid #ffb703; }
    .badge-blue { background: rgba(122, 252, 255, 0.2); color: #aefeff; border: 1px solid #7afcff; }
</style>
""", unsafe_allow_html=True)

# --- Hero Header ---
st.markdown("""
<div class="hero-box">
    <div class="hero-title">🧲 Withdrawal & Future Attraction Engine</div>
    <div class="hero-sub">Trust Break • Push–Pull Loop • Withdrawal Psychology • Future "Kya Karne Se Kya Hoga" Simulator</div>
</div>
""", unsafe_allow_html=True)

# --- Inputs Section ---
st.subheader("🎛️ 1. Past & Present Scenario")
with st.expander("Parameters Set Karein (Tap Karein)", expanded=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        trust_break = st.slider("💔 Past Trust Break / Dukh (1-10)", 1, 10, 8)
        past_effort = st.slider("❤️ Larke ka Past Effort / Pyaar (1-10)", 1, 10, 9)
        distance_gap = st.slider("📍 Doori / Gaon Gap ka Asar (1-10)", 1, 10, 7)
    with col2:
        girl_oscillation = st.slider("🔄 Larki ka Push-Pull / Mixed (1-10)", 1, 10, 8)
        boy_chase = st.slider("🏃 Wapsi ke baad Boy's Chase (1-10)", 1, 10, 9)
        withdrawal_strength = st.slider("🛑 Ab Larke ka Ignore / Withdrawal (1-10)", 1, 10, 8)
    with col3:
        genuine_move = st.toggle("✅ Genuine Self-Respect Withdrawal (Fake game nahi)", value=True)
        current_phase = st.selectbox("⏳ Abhi ka Overall Phase", [
            "Q1 — Accumulation (Distance & Base)",
            "Q2 — Testing / Push-Pull (Confusion)",
            "Q3 — Distribution (Clarity Move)",
            "Q4 — Decision (Continuation / Reversal)"
        ])

st.divider()

# --- BASE EMOTION CALCULATION ---
base_pull = (past_effort * 0.40) + (withdrawal_strength * 0.35) + (distance_gap * 0.25)
ego_shield = (trust_break * 0.50) + (girl_oscillation * 0.50)
chase_penalty = (boy_chase * 0.25) if boy_chase > 6 else 0

stages = [
    "Day 1–3\n(Ego/Denial)",
    "Week 1\n(Unease/Check)",
    "Week 2–3\n(Memory Replay)",
    "Week 4+\n(Peak Value/Attract)",
    "Outcome\n(Action/Let Go)"
]

# Base Withdrawal Curve
base_emotions = [
    max(1.0, 10 - ego_shield * 0.55),
    min(10.0, max(1.5, base_pull * 0.62 - chase_penalty * 0.3 + 1)),
    min(10.0, max(2.0, base_pull * 0.88 - chase_penalty * 0.2 + 1.2)),
    min(10.0, max(2.5, base_pull * 1.18 - chase_penalty * 0.1)),
    min(10.0, max(1.5, base_pull * 0.95 - ego_shield * 0.22))
]
peak_score = round(base_emotions[3], 1)

# --- TABS FOR CLEAN UI ---
tab_future, tab_mind, tab_strategy = st.tabs([
    "🔮 Future: Kya Karein To Kya Hoga?", 
    "🧠 Mind Timeline & Peak Analysis", 
    "📋 Strategy & Reality Check"
])

# =========================================================
# TAB 1: FUTURE SIMULATOR
# =========================================================
with tab_future:
    st.subheader("🔮 Future Action Simulator")
    st.caption("Select karein ke aage aap kya karenge — app batayega uska asar.")

    future_action = st.radio("Aapka Agla Kadam Kya Hoga?", [
        "1️⃣ Jald wapas message / Double-text (Day 2–5 mein chase dobara)",
        "2️⃣ Long emotional message / Guilt-trip / Full explanation",
        "3️⃣ Real No-Contact + Self Focus (3–4 Weeks consistent space)",
        "4️⃣ Indirect Social Proof (Apni life enjoy karna, stories, bina direct message)",
        "5️⃣ Agar woh khud aaye to Calm & Warm Boundary (Neutral-Positive reply)"
    ], horizontal=False)

    # Adjust emotions & metrics based on action
    future_emotions = base_emotions.copy()
    respect_index = 6.0
    cold_risk = 4.0
    reachout_chance = 45.0
    verdict_type = "info"
    verdict_title = ""
    verdict_desc = ""
    outcome_stage5 = ""

    if future_action.startswith("1️⃣"):
        # Early chase breaks scarcity
        future_emotions = [max(1, e * 0.75) for e in base_emotions]
        future_emotions[3] = max(2.0, peak_score * 0.55)
        future_emotions[4] = max(1.5, future_emotions[3] * 0.7)
        respect_index = max(2.0, 6.0 - withdrawal_strength * 0.4)
        cold_risk = 75.0
        reachout_chance = 20.0
        verdict_type = "danger"
        verdict_title = "🔴 Risk: Scarcity & Value Reset"
        verdict_desc = "Agar aap jald wapas message karenge, to larki ka dimagh samjhega ke aapka 'ignore' sirf ek drama/attention tactic tha. Respect gir jayega aur woh dobara cold/ignore mode mein ja sakti hai."
        outcome_stage5 = "Ego win karega; woh phir se casual/ignore behaviour par laut sakti hai."

    elif future_action.startswith("2️⃣"):
        # Emotional pressure
        future_emotions = [max(1, e * 0.85) for e in base_emotions]
        future_emotions[3] = max(2.0, peak_score * 0.62)
        future_emotions[4] = max(1.5, future_emotions[3] * 0.75)
        respect_index = max(2.5, 7.0 - trust_break * 0.45)
        cold_risk = 68.0
        reachout_chance = 25.0
        verdict_type = "warn"
        verdict_title = "🟠 Warning: Pressure Backfire"
        verdict_desc = "Trust break zyada hone ki wajah se long emotional paragraph usay overwhelmed ya defensive feel karwayega. Woh guilt se door bhagne ki koshish kar sakti hai."
        outcome_stage5 = "Defensive reply ya silent read; attraction ke bajaye emotional fatigue."

    elif future_action.startswith("3️⃣"):
        # Genuine no contact
        boost = 1.15 if genuine_move else 0.75
        future_emotions = [min(10.0, e * boost) for e in base_emotions]
        future_emotions[3] = min(10.0, peak_score * (1.15 if genuine_move else 0.8))
        respect_index = 9.0 if genuine_move else 4.5
        cold_risk = 22.0 if genuine_move else 55.0
        reachout_chance = 72.0 if genuine_move else 30.0
        verdict_type = "success" if genuine_move else "warn"
        verdict_title = "🟢 Peak Realization Zone" if genuine_move else "🟡 Fake Withdrawal Detected"
        verdict_desc = "Consistent 3–4 weeks ka real space Loss Aversion aur Memory Replay ko peak par le jata hai. Woh realize karti hai ke aap sach mein self-respect wale hain." if genuine_move else "Agar aap andar se sirf trigger karne ka wait kar rahe hain, to energy neediness ban kar leak hogi."
        outcome_stage5 = "High chance woh khud subtle approach/signal degi ya aapki value permanently barh jayegi."

    elif future_action.startswith("4️⃣"):
        # Indirect social proof
        future_emotions = [e * 1.05 for e in base_emotions]
        future_emotions[1] = min(10.0, future_emotions[1] + 0.8)
        future_emotions[2] = min(10.0, future_emotions[2] + 1.0)
        future_emotions[3] = min(10.0, peak_score + 0.9)
        respect_index = 8.2
        cold_risk = 30.0
        reachout_chance = 65.0
        verdict_type = "success"
        verdict_title = "🔵 Subtle Butterfly Effect"
        verdict_desc = "Bina direct message ke apni real life, growth aur calm vibe dikhana uske dimagh mein hyper-awareness aur curiosity paida karta hai—bina needy pressure ke."
        outcome_stage5 = "Curiosity peak par; woh khud react ya message karne ka soch sakti hai."

    else:
        # Calm & warm boundary when she approaches
        future_emotions = [min(10.0, e * 1.1) for e in base_emotions]
        future_emotions[3] = min(10.0, peak_score + 0.5)
        future_emotions[4] = 9.2
        respect_index = 9.5
        cold_risk = 12.0
        reachout_chance = 88.0
        verdict_type = "success"
        verdict_title = "🟢 Golden Conversion: Attraction → Connection"
        verdict_desc = "Jab woh approach kare aur aap over-excited hone ke bajaye calm, warm aur respectful rehte hain, to highest attraction lock hoti hai aur healthy connection ban sakta hai."
        outcome_stage5 = "Balanced connection; past trust break heal hone ka best rasta."

    # Plot Comparison
    fig, ax = plt.subplots(figsize=(10, 4.2))
    fig.patch.set_alpha(0.0)
    ax.set_facecolor((0.1, 0.1, 0.18, 0.5))

    x = np.arange(len(stages))
    ax.plot(x, base_emotions, marker='o', linestyle='--', linewidth=2, color='#7afcff', label='Base Withdrawal Curve')
    ax.plot(x, future_emotions, marker='s', linewidth=3, color='#ff758c', label='Selected Future Action Curve')

    ax.set_xticks(x)
    ax.set_xticklabels(stages, color='white', fontsize=9)
    ax.set_ylim(0, 11)
    ax.set_ylabel("Emotional Pull / Value (1-10)", color='white')
    ax.tick_params(colors='white')
    ax.grid(True, linestyle='--', alpha=0.25, color='white')
    ax.legend(facecolor='#1e1e2f', edgecolor='white', labelcolor='white')
    for spine in ax.spines.values():
        spine.set_color('rgba(255,255,255,0.2)')

    st.pyplot(fig)

    # Metrics Cards
    m1, m2, m3 = st.columns(3)
    m1.metric("🔥 Peak Attraction Score", f"{round(future_emotions[3], 1)} / 10")
    m2.metric("🛡️ Respect / Value Index", f"{round(respect_index, 1)} / 10")
    m3.metric("📩 Chance She Reaches Out / Realizes", f"{round(reachout_chance)}%")

    card_class = f"card-{verdict_type}"
    st.markdown(f"""
    <div class="card {card_class}">
        <h4>{verdict_title}</h4>
        <p>{verdict_desc}</p>
        <p><b>Final Outcome Forecast:</b> {outcome_stage5}</p>
        <p><span class="badge badge-red">Coldness Risk: {round(cold_risk)}%</span>
           <span class="badge badge-green">Value Peak: {round(future_emotions[3],1)}/10</span></p>
    </div>
    """, unsafe_allow_html=True)

    # What-if scenarios table
    st.subheader("📊 Quick Comparison: Har Action ka Nateeja")
    comp_df = pd.DataFrame({
        "Future Action": [
            "Jald Message / Chase",
            "Long Emotional Text",
            "Real No-Contact (Genuine)",
            "Indirect Social Proof",
            "Calm & Warm Boundary"
        ],
        "Respect Index": ["3–4 / 10", "3–5 / 10", "8–9.5 / 10", "7–8.5 / 10", "9–10 / 10"],
        "Peak Attraction": ["Low (Reset)", "Medium-Low", "Very High (8–10)", "High (7.5–9)", "Locked High (9+)"],
        "Risk": ["High (Taken for granted)", "Medium-High (Pressure)", "Low (If genuine)", "Low-Medium", "Very Low"]
    })
    st.dataframe(comp_df, use_container_width=True)


# =========================================================
# TAB 2: MIND TIMELINE & PEAK ANALYSIS
# =========================================================
with tab_mind:
    st.subheader("🧠 Girl's Mind: Stage-by-Stage Emotional Evolution")
    st.markdown(f"""
    <div class="card">
        <span class="badge badge-blue">Peak Score: {peak_score}/10</span>
        <span class="badge badge-yellow">Trust Break: {trust_break}/10</span>
        <span class="badge badge-green">Past Effort: {past_effort}/10</span>
        <p style="margin-top:10px;">Withdrawal ke baad larki ka dimagh Ego Shield se nikal kar Loss Aversion aur Nostalgia ki taraf jata hai. Neeche har stage ka detailed analysis hai:</p>
    </div>
    """, unsafe_allow_html=True)

    s1, s2, s3, s4, s5 = st.columns(5)
    s1.metric("Day 1–3", f"{round(base_emotions[0],1)}/10", "Ego/Denial")
    s2.metric("Week 1", f"{round(base_emotions[1],1)}/10", "Unease/Check")
    s3.metric("Week 2–3", f"{round(base_emotions[2],1)}/10", "Memory Replay")
    s4.metric("Week 4+", f"{round(base_emotions[3],1)}/10", "Peak Attract")
    s5.metric("Outcome", f"{round(base_emotions[4],1)}/10", "Action/Let Go")

    st.markdown(f"""
    <div class="card card-warn">
        <b>1️⃣ Day 1–3 — Ego & Denial:</b><br>
        Larki sochegi: <i>"Thoda naraaz hai, pehle bhi ignore kiya tha to wapas aaya tha."</i> Past trust break ({trust_break}/10) ki wajah se uska defensive shield abhi active hai.
    </div>
    <div class="card">
        <b>2️⃣ Week 1 — Unease & Hyper-Awareness:</b><br>
        Jab larka consistent ignore karega aur apni life mein busy dikhega, to uska dimagh <b>Availability Loss</b> notice karega. Woh chupke se check karegi ke woh kahan hai/kya kar raha hai.
    </div>
    <div class="card">
        <b>3️⃣ Week 2–3 — Memory Replay & Nostalgia:</b><br>
        Kyunki past effort {past_effort}/10 tha, ab dimagh negative moments ko fade kar ke achhi yaadein replay karta hai: <i>"Kya maine usay galat samjha?"</i>
    </div>
    <div class="card card-success">
        <b>4️⃣ Week 4+ — PEAK ATTRACTION / INSANE POINT ({peak_score}/10):</b><br>
        Yahan <b>Scarcity + Self-Respect + Fear of Loss</b> ek saath hit karte hain. Larki ko ehsaas hota hai ke yeh sach mein bahut chahta tha aur ab apni value pehchan chuka hai.
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# TAB 3: STRATEGY & REALITY CHECK
# =========================================================
with tab_strategy:
    st.subheader("📋 Timing Signal & Practical Rules")

    if current_phase.startswith("Q1"):
        badge = '<span class="badge badge-yellow">🟡 HOLD / OBSERVE</span>'
        phase_desc = "Q1 (Accumulation): Base building aur space ka waqt. Jaldbazi mein direct emotional move na karein."
    elif current_phase.startswith("Q2"):
        badge = '<span class="badge badge-red">🔴 WAIT & CALIBRATE</span>'
        phase_desc = "Q2 (Testing/Push-Pull): Mixed signals aur confusion ka phase. Yahan sirf calm observe karna sabse powerful hai."
    elif current_phase.startswith("Q3"):
        badge = '<span class="badge badge-green">🟢 GREEN — STEP FORWARD</span>'
        phase_desc = "Q3 (Distribution/Clarity): Agar warmth aur consistency clear ho, to respectful step lene ka sahi waqt."
    else:
        badge = '<span class="badge badge-blue">🟠 DECIDE / BOUNDARY</span>'
        phase_desc = "Q4 (Decision): Continuation ya reversal ka phase. Clear green signal par aage badhein, warna boundary rakhein."

    st.markdown(f"""
    <div class="card">
        {badge}
        <p style="margin-top:8px;"><b>Current Phase:</b> {phase_desc}</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("⚖️ Golden Rules (Fractal Loop Break)")
    st.markdown("""
    - **No Fake Withdrawal:** Ignore/space tabhi kaam karta hai jab aap waqai apni self-respect aur goals par focus karein.
    - **No Double-Texting During Gap:** Apni energy stabil rakhein taake scarcity real lage.
    - **Values & Consistency:** Sirf words par nahi, repeated calm actions aur respect par dhyan dein.
    - **Trust Break Ka Ilaaj:** Past dukh/dhoka hamesha space se heal hota hai, pressure ya guilt se nahi.
    - **Attraction → Connection:** Jab woh approach kare, ego dikhaye bina calm aur warm boundary rakhein.
    """)
