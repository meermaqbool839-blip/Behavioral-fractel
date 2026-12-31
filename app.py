import streamlit as st
import pandas as pd

st.set_page_config(page_title="Me vs Her — Behavioral & Timing Analyzer", layout="centered")
st.title("🧠❤️ Me vs Her — Nature & Timing Analyzer")
st.caption("Past–Present–Future aur Fractal Behavior pattern se beech ka dynamic samjhein.")

# --- Inputs ---
st.header("1️⃣ Dono Ki Current Halat Dalein")

col1, col2 = st.columns(2)

with col1:
    st.subheader("👤 Aap (You)")
    y_trust = st.slider("Aapka Trust / Interest (1-10)", 1, 10, 7)
    y_stress = st.slider("Aapka Overthinking / Stress (1-10)", 1, 10, 6)
    y_reply = st.number_input("Aapka Avg Reply Time (minutes)", 1, 1440, 10)
    y_consistency = st.slider("Aapki Consistency (Past se ab tak) (1-10)", 1, 10, 7)
    y_phase = st.selectbox("Aapka Current Mindset", [
        "Q1: Observe / Wait (Accumulation)",
        "Q2: Confused / Testing (Manipulation phase)",
        "Q3: Clear / Ready to move (Distribution)",
        "Q4: Stable / Decide"
    ])

with col2:
    st.subheader("👩 Woh Larki (Her)")
    h_trust = st.slider("Uski Interest / Trust (1-10)", 1, 10, 6)
    h_stress = st.slider("Uski Stress / Mood swings (1-10)", 1, 10, 5)
    h_reply = st.number_input("Uski Avg Reply Time (minutes)", 1, 1440, 25)
    h_consistency = st.slider("Uski Consistency (Past se ab tak) (1-10)", 1, 10, 6)
    h_phase = st.selectbox("Uski Current Mindset", [
        "Q1: Observe / Wait (Accumulation)",
        "Q2: Confused / Testing (Manipulation phase)",
        "Q3: Clear / Ready to move (Distribution)",
        "Q4: Stable / Decide"
    ])

values_match = st.slider("Values / Thinking Match (1-10)", 1, 10, 6)
past_pattern = st.selectbox("Past mein kaisa pattern raha?", [
    "Achhi baat hoti thi, phir gap aa jata tha",
    "Mixed signals / kabhi bhi close kabhi door",
    "Sirf normal / friendly baat hoti hai",
    "Ab tak zyada clear interaction nahi hua"
])

# --- Analysis Logic ---
st.divider()
st.header("2️⃣ Result: Nature, Fractal Pattern & Future Timing")

if st.button("🔍 Analyze Karo", type="primary"):

    # 1. Nature / Dynamic Score
    avg_trust = (y_trust + h_trust) / 2
    gap_trust = y_trust - h_trust
    avg_stress = (y_stress + h_stress) / 2
    reply_diff = abs(y_reply - h_reply)

    st.subheader("🌿 Aap Dono Ka Nature / Dynamic")
    if avg_trust >= 7 and values_match >= 7 and avg_stress <= 5:
        st.success("🟢 **Balanced & Genuine Connection:** Dono taraf interest aur values match ho rahe hain. Communication natural hai.")
    elif gap_trust >= 3:
        st.warning("🟡 **Imbalance (Aap zyada invest kar rahe hain):** Aapka interest/effort zyada hai aur uska thoda kam. Isse pursuer-distancer loop ban sakta hai.")
    elif gap_trust <= -3:
        st.warning("🟡 **Woh zyada interested lag rahi hai:** Aap thoda peeche hain ya confused hain. Usay clarity chahiye.")
    else:
        st.info("🔵 **Mixed / Testing Zone:** Abhi dono taraf se full clarity nahi hai. Thoda time aur observation zaroori hai.")

    # 2. Fractal / Loop Pattern (Self-Organization / Emergence)
    st.subheader("🔁 Fractal / Repeat Pattern (Emergence Loop)")
    if past_pattern == "Mixed signals / kabhi bhi close kabhi door":
        st.error("🔁 **Push-Pull Loop:** Jab connection close hota hai to overthinking ya testing shuru ho jati hai, phir distance aa jata hai. Yeh pattern chote-chote baaton mein repeat ho raha hai.")
    elif past_pattern == "Achhi baat hoti thi, phir gap aa jata tha":
        st.warning("🔁 **Gap Cycle:** Baat achi chalti hai lekin consistency toot jati hai. Ismein expectations aur reply timing ka farq kaam kar raha hai.")
    elif past_pattern == "Sirf normal / friendly baat hoti hai":
        st.info("🔁 **Safe Zone:** Abhi tak clear romantic/close signal nahi bana, interaction surface level par hai.")
    else:
        st.info("🔁 **Building Phase:** Past data kam hai, abhi naye interaction se hi pattern banega.")

    # 3. Past-Present-Future / Timing ("Kab Kya Hoga")
    st.subheader("⏳ Past–Present–Future Timing (Quarterly Logic)")

    combined_phase = "Q2 (Manipulation / Testing / Confusion)"
    if "Q3" in y_phase or "Q3" in h_phase:
        combined_phase = "Q3 (Distribution / Clarity Move)"
    elif "Q1" in y_phase and "Q1" in h_phase:
        combined_phase = "Q1 (Accumulation / Observation)"
    elif "Q4" in y_phase or "Q4" in h_phase:
        combined_phase = "Q4 (Continuation ya Reversal / Final Decision)"

    if combined_phase.startswith("Q1"):
        st.info("📌 **Abhi Q1 (Accumulation) hai:** Aajkal 'wait aur observe' ka waqt hai. Abhi bara emotional step ya force mat karein; trust build hone dein.")
    elif combined_phase.startswith("Q2"):
        st.warning("📌 **Abhi Q2 (Manipulation/Testing) hai:** Confusion, mixed replies aur mood swings is phase ka hissa hain. Jo dikh raha hai woh hamesha asal baat nahi hoti. Aajkal sabr aur calm rehna sabse zaroori hai.")
    elif combined_phase.startswith("Q3"):
        st.success("📌 **Abhi Q3 (Distribution/Clarity) hai:** Agar dono consistent hain to asal clarity aur achi direction samne aa sakti hai. Clear, honest aur normal baat-cheet ka faida hoga.")
    else:
        st.warning("📌 **Abhi Q4 (Decision / Boundary) hai:** Pattern clear ho raha hai — ya to cheezein stable/aage badhengi ya phir clarity ke liye boundary set karni hogi.")

    # 4. Actionable Advice
    st.subheader("💡 Kya Karein / Kya Na Karein")
    if reply_diff > 30:
        st.write("• **Reply Time Gap zyada hai:** Double-texting ya overthinking se bachein. Apni energy ko balanced rakhein.")
    if y_stress >= 7:
        st.write("• **Aapka Stress zyada hai:** Abhi emotional decision na lein. Pehle mind calm karein, phir baat karein.")
    if h_trust < 5:
        st.write("• **Uski Trust/Interest abhi kam dikh rahi hai:** Space dein aur forced proof/validation na mangein.")
    if h_consistency < 5:
        st.write("• **Uski Consistency kam hai:** Sirf words par nahi, repeated actions par dhyan dein.")
    st.write("• **Golden Rule:** Asal nature hamesha **actions aur respectful communication** se pata chalta hai, sirf guesswork se nahi.")

    # Score Summary Table
    summary = pd.DataFrame({
        "Metric": ["Avg Trust", "Trust Gap (You - Her)", "Avg Stress", "Reply Time Gap (min)", "Values Match"],
        "Value": [avg_trust, gap_trust, avg_stress, reply_diff, values_match]
    })
    st.dataframe(summary, use_container_width=True)
