
import os
import sqlite3
from datetime import datetime

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from openai import OpenAI
from sklearn.ensemble import IsolationForest, RandomForestRegressor


# =====================================================
# 1. APP CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="FDIS | Fractal Decision Intelligence",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #090d16;
    color: #edf2f7;
}
[data-testid="stSidebar"] {
    background: #111827;
}
[data-testid="stMetric"] {
    background: #172131;
    border: 1px solid #29384c;
    padding: 15px;
    border-radius: 12px;
}
.stChatMessage {
    border-radius: 12px;
}
h1, h2, h3 {
    color: #e5edf8;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# 2. OPENAI CONNECTION
# =====================================================

try:
    API_KEY = st.secrets.get("OPENAI_API_KEY", "")
except Exception:
    API_KEY = ""

API_KEY = API_KEY or os.getenv("OPENAI_API_KEY", "")

try:
    MODEL = st.secrets.get("OPENAI_MODEL", "gpt-6.3-astra")
except Exception:
    MODEL = os.getenv("OPENAI_MODEL", "gpt-6.3-astra")

client = OpenAI(api_key=API_KEY) if API_KEY else None


FDIS_INSTRUCTIONS = """
Tum FDIS ho: Fractal Decision Intelligence System.

Tumhara kaam insani decisions, personal situations, business,
risk aur future ke possible scenarios ko samajhna hai.

LANGUAGE:
- Har jawab Roman Urdu mein do.
- Urdu script use na karo.
- English technical terms zaroorat par use kar sakte ho.
- User jis zuban mein sawal kare, jawab Roman Urdu mein hi do.
- Natural, simple aur friendly Roman Urdu likho.

INTELLIGENCE:
- User ki poori situation samjho.
- Sirf generic jawab mat do.
- Problem ke possible causes identify karo.
- Repeated behaviour aur patterns samjhao.
- Relevant information missing ho to sawal poochho.
- Possible future scenarios aur unki uncertainty batao.
- Risk, benefits aur trade-offs explain karo.
- Practical aur realistic next steps do.
- User ke pichle messages ka context use karo.
- Facts, assumptions aur guesses mein farq rakho.
- Bina evidence exact future prediction mat karo.
- User ko judge, shame ya blame mat karo.

HUMAN MIND:
- Emotions aur behaviour par empathetic tareeqe se baat karo.
- Psychological diagnosis mat do.
- Agar user immediate danger, self-harm ya kisi aur ko harm
  karne ka irada bataye, to safety ko priority do aur foran
  trusted person ya local emergency/professional help lene ko kaho.

BUSINESS:
- Revenue, expenses, customers, operations, competition,
  cash flow aur business lifecycle ko consider karo.
- Data na ho to assumptions clear rakho.
- Profit ya growth guarantee mat karo.

ANSWER STYLE:
Situation ki samajh
Mumkin wajahen
Hidden patterns
Possible future scenarios
Risks
Practical next steps

Har sawal par zaroori nahi ke ye tamam headings use karo.
Simple sawal ka simple jawab do.
"""


def ask_fdis(question, history):
    if client is None:
        raise ValueError(
            "OPENAI_API_KEY configure nahi hai. "
            "Streamlit Secrets mein API key add karo."
        )

    messages = []

    for msg in history[-12:]:
        messages.append({
            "role": msg["role"],
            "content": msg["content"]
        })

    messages.append({
        "role": "user",
        "content": question
    })

    response = client.responses.create(
        model=MODEL,
        instructions=FDIS_INSTRUCTIONS,
        input=messages
    )

    return response.output_text


# =====================================================
# 3. DATABASE
# =====================================================

conn = sqlite3.connect(
    "fdis_database.db",
    check_same_thread=False
)

conn.execute("""
CREATE TABLE IF NOT EXISTS decisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT,
    decision TEXT,
    evaluation REAL
)
""")

conn.commit()


def save_decision(decision, score):
    conn.execute(
        "INSERT INTO decisions (created_at, decision, evaluation) VALUES (?, ?, ?)",
        (datetime.now().isoformat(), decision, score)
    )
    conn.commit()


# =====================================================
# 4. FRACTAL ENGINE
# =====================================================

def higuchi_dimension(data, kmax=8):
    x = np.asarray(data, dtype=float)
    x = x[np.isfinite(x)]

    if len(x) < 40 or np.std(x) == 0:
        return None

    scales = []
    lengths = []

    for k in range(1, min(kmax, len(x) // 4) + 1):
        values = []

        for m in range(k):
            segment = x[m::k]

            if len(segment) < 2:
                continue

            length = np.sum(np.abs(np.diff(segment)))
            length *= (len(x) - 1) / ((len(segment) - 1) * k)
            values.append(length)

        if values and np.mean(values) > 0:
            scales.append(k)
            lengths.append(np.mean(values))

    if len(lengths) < 3:
        return None

    slope = np.polyfit(
        np.log(1 / np.array(scales)),
        np.log(np.array(lengths)),
        1
    )[0]

    return float(np.clip(slope, 0, 2))


def analyze_patterns(data):
    x = np.asarray(data, dtype=float)
    x = x[np.isfinite(x)]

    if len(x) < 40:
        raise ValueError("Kam az kam 40 numerical observations chahiye.")

    fd = higuchi_dimension(x)

    model = IsolationForest(
        contamination=0.05,
        random_state=42
    )

    anomaly_flags = model.fit_predict(x.reshape(-1, 1)) == -1

    return fd, anomaly_flags


def forecast_series(data, steps=10):
    x = np.asarray(data, dtype=float)
    x = x[np.isfinite(x)]

    lag = 5

    if len(x) < 40:
        return None

    features = []
    targets = []

    for i in range(lag, len(x)):
        features.append(x[i-lag:i])
        targets.append(x[i])

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=5,
        random_state=42
    )

    model.fit(np.array(features), np.array(targets))

    window = list(x[-lag:])
    predictions = []

    for _ in range(steps):
        prediction = float(
            model.predict(
                np.array(window[-lag:]).reshape(1, -1)
            )[0]
        )

        predictions.append(prediction)
        window.append(prediction)

    return predictions


# =====================================================
# 5. SIDEBAR
# =====================================================

st.sidebar.title("🧠 FDIS")
st.sidebar.caption("Fractal Decision Intelligence System")

page = st.sidebar.radio(
    "MAIN NAVIGATION",
    [
        "Command Center",
        "AI Human Mind",
        "Fractal Intelligence",
        "Business Intelligence",
        "Future Simulator",
        "Risk Intelligence",
        "Decision History"
    ]
)

st.sidebar.divider()

if client:
    st.sidebar.success("AI Connection Configured")
else:
    st.sidebar.error("AI API Key Missing")

st.sidebar.caption("FDIS Experimental Platform")


# =====================================================
# 6. COMMAND CENTER
# =====================================================

if page == "Command Center":

    st.title("FDIS Intelligence Command Center")

    st.write(
        "Fractal analysis, human intelligence, business "
        "understanding aur future scenario simulation."
    )

    a, b, c = st.columns(3)

    a.metric("Platform", "ONLINE")
    b.metric("AI Assistant", "CONNECTED" if client else "NOT CONFIGURED")
    c.metric("Intelligence Engines", "5")

    st.divider()

    modules = [
        ("01", "AI Human Mind", "Personal situations aur decisions ka analysis"),
        ("02", "Fractal Intelligence", "Numerical patterns aur complexity"),
        ("03", "Business Intelligence", "Business performance aur lifecycle"),
        ("04", "Future Simulator", "Possible future scenarios"),
        ("05", "Risk Intelligence", "Potential risks aur warning signals")
    ]

    for i in range(0, len(modules), 2):
        left, right = st.columns(2)

        for col, item in zip([left, right], modules[i:i+2]):
            with col:
                with st.container(border=True):
                    st.subheader(item[0] + " | " + item[1])
                    st.write(item[2])

    st.info(
        "AI Human Mind section mein apni koi bhi situation "
        "Roman Urdu mein likh kar analysis le sakte ho."
    )


# =====================================================
# 7. AI HUMAN MIND
# =====================================================

elif page == "AI Human Mind":

    st.title("🧠 FDIS Human Mind Intelligence")

    st.write(
        "Apni personal, family, career, business ya daily life "
        "ki koi bhi situation Roman Urdu mein likho."
    )

    if "fdis_chat" not in st.session_state:
        st.session_state.fdis_chat = []

    for message in st.session_state.fdis_chat:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Misal: Mera business down ho raha hai, kya wajah ho sakti hai?"
    )

    if question:

        previous_history = st.session_state.fdis_chat.copy()

        st.session_state.fdis_chat.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("FDIS tumhari situation analyze kar raha hai..."):

                try:
                    answer = ask_fdis(
                        question,
                        previous_history
                    )

                    st.markdown(answer)

                    st.session_state.fdis_chat.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as error:
                    st.error(
                        "AI response nahi mil saka. "
                        "API key, model access aur billing check karo."
                    )
                    st.caption(str(error))

                    st.session_state.fdis_chat.pop()

    col1, col2 = st.columns(2)

    with col1:
        if st.button("New Conversation"):
            st.session_state.fdis_chat = []
            st.rerun()

    with col2:
        if st.button("Download Conversation"):
            chat_text = "\n\n".join(
                f"{m['role'].upper()}: {m['content']}"
                for m in st.session_state.fdis_chat
            )

            st.download_button(
                "Download Chat",
                chat_text,
                "fdis_conversation.txt"
            )


# =====================================================
# 8. FRACTAL INTELLIGENCE
# =====================================================

elif page == "Fractal Intelligence":

    st.title("🔬 Fractal Intelligence Engine")

    st.write(
        "CSV upload karke numerical time-series patterns "
        "aur unusual observations analyze karo."
    )

    file = st.file_uploader(
        "Upload historical data CSV",
        type=["csv"]
    )

    if file:

        df = pd.read_csv(file)

        numeric_columns = df.select_dtypes(
            include=np.number
        ).columns.tolist()

        if not numeric_columns:
            st.error("CSV mein numerical column nahi mila.")
            st.stop()

        selected = st.selectbox(
            "Numerical column select karo",
            numeric_columns
        )

        data = df[selected].dropna().values

    else:

        np.random.seed(42)
        data = np.cumsum(
            np.random.normal(0, 1, 500)
        ) + 100

        st.info("Demo data loaded hai. Apna CSV bhi upload kar sakte ho.")

    if len(data) < 40:
        st.warning("Kam az kam 40 observations zaroori hain.")
        st.stop()

    fd, anomalies = analyze_patterns(data)
    forecasts = forecast_series(data)

    a, b, c = st.columns(3)

    a.metric(
        "Fractal Dimension",
        f"{fd:.3f}" if fd is not None else "N/A"
    )

    b.metric(
        "Anomalies Detected",
        int(anomalies.sum())
    )

    c.metric(
        "Observations",
        len(data)
    )

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        y=data,
        mode="lines",
        name="Historical Data"
    ))

    anomaly_indices = np.where(anomalies)[0]

    fig.add_trace(go.Scatter(
        x=anomaly_indices,
        y=data[anomalies],
        mode="markers",
        name="Unusual Observations",
        marker=dict(color="red", size=8)
    ))

    if forecasts:
        future_x = list(
            range(len(data), len(data) + len(forecasts))
        )

        fig.add_trace(go.Scatter(
            x=future_x,
            y=forecasts,
            mode="lines+markers",
            name="Experimental Forecast",
            line=dict(dash="dash")
        ))

    fig.update_layout(
        template="plotly_dark",
        title="Fractal Pattern and Anomaly Analysis",
        xaxis_title="Observation",
        yaxis_title="Value"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.warning(
        "Fractal dimension aur ML forecast exploratory estimates hain. "
        "Inhein guaranteed future prediction na samjhein."
    )


# =====================================================
# 9. BUSINESS INTELLIGENCE
# =====================================================

elif page == "Business Intelligence":

    st.title("🏢 Business Intelligence Engine")

    st.write(
        "Apne business ke current numbers enter karo."
    )

    col1, col2 = st.columns(2)

    with col1:
        revenue = st.number_input(
            "Monthly revenue",
            min_value=0.0,
            value=100000.0
        )

        expenses = st.number_input(
            "Monthly expenses",
            min_value=0.0,
            value=70000.0
        )

    with col2:
        customers = st.number_input(
            "Monthly customers",
            min_value=0,
            value=100
        )

        growth = st.slider(
            "Expected monthly growth (%)",
            -30, 50, 5
        )

    stage = st.selectbox(
        "Business lifecycle stage",
        [
            "Idea",
            "Startup",
            "Early Operations",
            "Growth",
            "Expansion",
            "Maturity",
            "Exit"
        ]
    )

    profit = revenue - expenses
    margin = profit / revenue * 100 if revenue > 0 else 0

    a, b, c = st.columns(3)

    a.metric("Revenue", f"{revenue:,.0f}")
    b.metric("Expenses", f"{expenses:,.0f}")
    c.metric("Profit", f"{profit:,.0f}")

    st.metric("Profit Margin", f"{margin:.1f}%")

    st.write("Business stage:", stage)
    st.write("Customers:", customers)
    st.write("Growth assumption:", f"{growth}%")

    if profit < 0:
        st.error("Current figures ke mutabiq business loss mein hai.")
    elif margin < 15:
        st.warning("Profit margin par nazar rakhna zaroori hai.")
    else:
        st.success("Entered figures ke mutabiq business profitable hai.")

    if st.button("Ask AI to Analyze My Business"):

        prompt = f"""
        Mere business ka analysis karo.

        Monthly revenue: {revenue}
        Monthly expenses: {expenses}
        Monthly customers: {customers}
        Expected growth: {growth} percent
        Lifecycle stage: {stage}

        Roman Urdu mein possible problems, opportunities,
        risks aur next steps samjhao.
        """

        try:
            with st.spinner("Business analysis ho raha hai..."):
                answer = ask_fdis(prompt, [])

            st.subheader("FDIS AI Business Analysis")
            st.markdown(answer)

        except Exception as error:
            st.error("AI analysis failed. API connection check karo.")
            st.caption(str(error))


# =====================================================
# 10. FUTURE SIMULATOR
# =====================================================

elif page == "Future Simulator":

    st.title("🔮 Future Scenario Simulator")

    st.write(
        "Business revenue aur expenses ke assumptions par "
        "possible future outcomes simulate karo."
    )

    revenue = st.number_input(
        "Current monthly revenue",
        min_value=1.0,
        value=100000.0
    )

    expenses = st.number_input(
        "Current monthly expenses",
        min_value=0.0,
        value=70000.0
    )

    growth = st.slider(
        "Expected monthly revenue growth (%)",
        -30, 50, 5
    )

    runs = st.slider(
        "Simulation runs",
        500, 10000, 3000, 500
    )

    if st.button("Run Future Simulation", type="primary"):

        rng = np.random.default_rng()

        revenue_growth = rng.normal(
            growth / 100,
            0.08,
            runs
        )

        cost_growth = rng.normal(
            0.04,
            0.05,
            runs
        )

        future_revenue = revenue * (1 + revenue_growth)
        future_costs = expenses * (1 + cost_growth)

        outcomes = future_revenue - future_costs

        positive_probability = np.mean(outcomes > 0) * 100

        a, b, c = st.columns(3)

        a.metric(
            "Median Profit",
            f"{np.median(outcomes):,.0f}"
        )

        b.metric(
            "Positive Profit Scenarios",
            f"{positive_probability:.1f}%"
        )

        c.metric(
            "Worst 5% Scenario",
            f"{np.percentile(outcomes, 5):,.0f}"
        )

        fig = go.Figure()

        fig.add_trace(go.Histogram(
            x=outcomes,
            nbinsx=45,
            name="Possible Outcomes"
        ))

        fig.add_vline(
            x=0,
            line_dash="dash",
            annotation_text="Break-even"
        )

        fig.update_layout(
            template="plotly_dark",
            title="Possible One-Month Profit Outcomes",
            xaxis_title="Profit",
            yaxis_title="Scenario Count"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption(
            "Simulation assumptions par based hai. "
            "Ye guaranteed forecast nahi."
        )


# =====================================================
# 11. RISK INTELLIGENCE
# =====================================================

elif page == "Risk Intelligence":

    st.title("⚠️ Risk Intelligence Engine")

    st.write(
        "Apne business ya project ke risk factors assess karo."
    )

    financial = st.slider("Financial risk", 0, 100, 30)
    operational = st.slider("Operational risk", 0, 100, 30)
    market = st.slider("Market risk", 0, 100, 30)
    management = st.slider("Management risk", 0, 100, 30)

    score = (
        financial * 0.35
        + operational * 0.25
        + market * 0.25
        + management * 0.15
    )

    st.metric("Combined Risk Index", f"{score:.1f}/100")

    if score < 30:
        st.success("Entered ratings ke mutabiq assessed risk lower hai.")
    elif score < 65:
        st.warning("Entered ratings ke mutabiq assessed risk moderate hai.")
    else:
        st.error("Entered ratings ke mutabiq assessed risk high hai.")

    chart = pd.DataFrame(
        {
            "Risk Score": [
                financial,
                operational,
                market,
                management
            ]
        },
        index=[
            "Financial",
            "Operational",
            "Market",
            "Management"
        ]
    )

    st.bar_chart(chart)

    if st.button("Ask AI for Risk Analysis"):

        prompt = f"""
        Mere risk assessment ki analysis karo.

        Financial risk: {financial}/100
        Operational risk: {operational}/100
        Market risk: {market}/100
        Management risk: {management}/100

        Roman Urdu mein possible consequences,
        additional information required aur risk reduction
        ke practical steps batao.
        """

        try:
            with st.spinner("Risk analysis ho raha hai..."):
                answer = ask_fdis(prompt, [])

            st.subheader("FDIS AI Risk Analysis")
            st.markdown(answer)

        except Exception as error:
            st.error("AI connection issue.")
            st.caption(str(error))


# =====================================================
# 12. DECISION HISTORY
# =====================================================

elif page == "Decision History":

    st.title("📚 Decision History")

    history = pd.read_sql_query(
        "SELECT * FROM decisions ORDER BY id DESC",
        conn
    )

    if history.empty:
        st.info("Abhi koi decision save nahi hua.")
    else:
        st.dataframe(
            history,
            use_container_width=True
        )

        st.download_button(
            "Download Decision History",
            history.to_csv(index=False).encode("utf-8"),
            "fdis_decision_history.csv",
            "text/csv"
        )


# =====================================================
# 13. FOOTER
# =====================================================

st.divider()

st.caption(
    "FDIS | Fractal Decision Intelligence System | "
    "Experimental AI Platform"
)
