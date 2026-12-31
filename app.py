
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import sqlite3
from datetime import datetime
from sklearn.ensemble import IsolationForest, RandomForestRegressor
from sklearn.preprocessing import StandardScaler

# ================= APP CONFIG =================

st.set_page_config(
    page_title="FDIS Intelligence System",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background:#090d16;color:#f2f4f8;}
[data-testid="stSidebar"] {background:#111827;}
[data-testid="stMetric"] {
 background:#172131;
 border:1px solid #29384c;
 padding:15px;
 border-radius:12px;
}
h1,h2,h3 {color:#dce7f5;}
</style>
""", unsafe_allow_html=True)

# ================= DATABASE =================

conn = sqlite3.connect("fdis_data.db", check_same_thread=False)

conn.execute("""
CREATE TABLE IF NOT EXISTS decisions (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 date TEXT,
 decision TEXT,
 score REAL
)
""")
conn.commit()

def save_decision(decision, score):
    conn.execute(
        "INSERT INTO decisions (date, decision, score) VALUES (?, ?, ?)",
        (datetime.now().isoformat(), decision, score)
    )
    conn.commit()

# ================= FRACTAL ENGINE =================

def higuchi_dimension(data, kmax=8):
    x = np.asarray(data, dtype=float)

    if len(x) < 40 or np.std(x) == 0:
        return None

    scales, lengths = [], []

    for k in range(1, kmax + 1):
        values = []

        for m in range(k):
            segment = x[m::k]
            if len(segment) < 2:
                continue

            length = np.sum(np.abs(np.diff(segment)))
            length *= (len(x)-1) / ((len(segment)-1)*k)
            values.append(length)

        if values and np.mean(values) > 0:
            scales.append(k)
            lengths.append(np.mean(values))

    if len(lengths) < 3:
        return None

    slope = np.polyfit(
        np.log(1/np.array(scales)),
        np.log(np.array(lengths)),
        1
    )[0]

    return float(np.clip(slope, 0, 2))


# ================= MACHINE LEARNING =================

def detect_anomalies(data):
    x = np.asarray(data).reshape(-1, 1)

    model = IsolationForest(
        contamination=0.05,
        random_state=42
    )

    labels = model.fit_predict(x)
    return labels == -1


def train_forecaster(data, steps=5):
    data = np.asarray(data, dtype=float)

    lag = 5
    if len(data) < 40:
        return None

    X, y = [], []

    for i in range(lag, len(data)):
        X.append(data[i-lag:i])
        y.append(data[i])

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=5,
        random_state=42
    )

    model.fit(X, y)

    window = list(data[-lag:])
    forecasts = []

    for _ in range(steps):
        prediction = float(model.predict(
            np.array(window[-lag:]).reshape(1, -1)
        )[0])

        forecasts.append(prediction)
        window.append(prediction)

    return forecasts


# ================= NAVIGATION =================

st.sidebar.title("FDIS")
st.sidebar.caption("Fractal Decision Intelligence")

page = st.sidebar.radio(
    "INTELLIGENCE MODULES",
    [
        "Command Center",
        "Fractal AI Lab",
        "Human Mind Intelligence",
        "Business Intelligence",
        "Future Simulator",
        "Risk Detection",
        "Decision History"
    ]
)

# ================= DASHBOARD =================

if page == "Command Center":

    st.title("FDIS | Intelligence Command Center")
    st.caption("Fractal patterns • Machine Learning • Decision Intelligence")

    a,b,c = st.columns(3)
    a.metric("System", "ONLINE")
    b.metric("ML Engines", "2")
    c.metric("Version", "2.0")

    st.divider()

    st.subheader("Intelligence Architecture")

    modules = [
        ("01","Fractal Engine","Mathematical complexity analysis"),
        ("02","Machine Learning","Pattern anomalies and forecasting"),
        ("03","Mind Engine","Decision evaluation"),
        ("04","Business Engine","Business performance analysis"),
        ("05","Risk Engine","Risk and unusual pattern detection"),
        ("06","Future Simulator","Possible future scenarios")
    ]

    for i in range(0,len(modules),2):
        left,right = st.columns(2)
        for col,item in zip([left,right],modules[i:i+2]):
            with col:
                with st.container(border=True):
                    st.subheader(item[0]+" | "+item[1])
                    st.write(item[2])

    st.info("Select an intelligence module from the sidebar.")

# ================= FRACTAL AI LAB =================

elif page == "Fractal AI Lab":

    st.title("Fractal & Machine Learning Lab")

    uploaded = st.file_uploader(
        "Upload historical numerical data CSV",
        type=["csv"]
    )

    if uploaded:
        df = pd.read_csv(uploaded)
        columns = df.select_dtypes(include=np.number).columns.tolist()

        if not columns:
            st.error("CSV must contain numerical data.")
            st.stop()

        column = st.selectbox("Select data series",columns)
        data = df[column].dropna().values.astype(float)

    else:
        np.random.seed(42)
        data = np.cumsum(np.random.normal(0,1,500))+100
        st.info("Demo time-series data loaded. Upload your own data for analysis.")

    if len(data) < 40:
        st.warning("At least 40 observations are required.")
        st.stop()

    fd = higuchi_dimension(data)
    anomalies = detect_anomalies(data)
    forecasts = train_forecaster(data)

    a,b,c = st.columns(3)

    a.metric("Fractal Dimension",
             f"{fd:.3f}" if fd is not None else "N/A")
    b.metric("Detected Anomalies",int(anomalies.sum()))
    c.metric("Data Points",len(data))

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        y=data,
        name="Observed Data",
        mode="lines"
    ))

    positions = np.where(anomalies)[0]

    fig.add_trace(go.Scatter(
        x=positions,
        y=data[anomalies],
        mode="markers",
        name="Anomalies",
        marker=dict(color="red",size=8)
    ))

    if forecasts:
        future_x = list(range(len(data),len(data)+len(forecasts)))

        fig.add_trace(go.Scatter(
            x=future_x,
            y=forecasts,
            mode="lines+markers",
            name="ML Forecast",
            line=dict(dash="dash")
        ))

    fig.update_layout(
        template="plotly_dark",
        title="Pattern, Anomalies and Forecast",
        xaxis_title="Observation",
        yaxis_title="Value"
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Machine Learning Findings")

    st.write("Anomaly detection: Isolation Forest")
    st.write("Forecasting: Random Forest regression")

    st.warning(
        "Forecasts are experimental. Random Forest recursive forecasts "
        "can drift and must be validated on unseen historical data."
    )

    if fd is not None:
        st.write("Estimated fractal dimension:",round(fd,4))

# ================= HUMAN MIND =================

elif page == "Human Mind Intelligence":

    st.title("Human Decision Intelligence")

    decision = st.text_area("Describe your decision")

    impact = st.slider("Potential impact",0,100,50)
    confidence = st.slider("Confidence in information",0,100,50)
    reversibility = st.slider("Ability to reverse decision",0,100,50)
    repetition = st.slider("Similar past mistakes / repetition",0,100,30)

    if st.button("Analyze and Save Decision"):

        if not decision.strip():
            st.error("Describe your decision first.")

        else:
            score = (
                impact*0.30 +
                confidence*0.30 +
                reversibility*0.20 +
                (100-repetition)*0.20
            )

            save_decision(decision,score)

            st.metric("Decision Evaluation",f"{score:.1f}/100")

            if score >= 70:
                st.success("Strong evaluation score. Verify assumptions.")
            elif score >= 40:
                st.warning("More information and risk review recommended.")
            else:
                st.error("Weak evaluation. Reconsider before acting.")

            st.info("Decision saved to FDIS history.")

# ================= BUSINESS =================

elif page == "Business Intelligence":

    st.title("Business Intelligence Engine")

    revenue = st.number_input("Monthly revenue",min_value=0.0,value=100000.0)
    costs = st.number_input("Monthly expenses",min_value=0.0,value=70000.0)

    growth = st.slider("Expected monthly revenue growth (%)",-30,50,5)

    profit = revenue-costs
    margin = profit/revenue*100 if revenue else 0

    a,b,c = st.columns(3)
    a.metric("Revenue",f"{revenue:,.0f}")
    b.metric("Profit",f"{profit:,.0f}")
    c.metric("Profit Margin",f"{margin:.1f}%")

    stage = st.selectbox(
        "Business lifecycle stage",
        ["Idea","Startup","Operations","Growth","Expansion","Maturity","Exit"]
    )

    st.subheader("Business Assessment")
    st.write("Current lifecycle:",stage)

    if profit < 0:
        st.error("Business currently operates at a loss.")
    elif margin < 15:
        st.warning("Profit margin is relatively low.")
    else:
        st.success("Current operating figures show a positive margin.")

    st.caption("This is an assessment of entered figures, not an audited business valuation.")

# ================= FUTURE SIMULATOR =================

elif page == "Future Simulator":

    st.title("Monte Carlo Future Simulator")

    revenue = st.number_input("Current monthly revenue",min_value=1.0,value=100000.0)
    costs = st.number_input("Current monthly costs",min_value=0.0,value=70000.0)
    growth = st.slider("Expected growth (%)",-30,50,5)
    count = st.slider("Simulation count",500,10000,3000,500)

    if st.button("Simulate Future"):

        rng = np.random.default_rng(42)

        g = rng.normal(growth/100,0.08,count)
        c = rng.normal(0.04,0.05,count)

        outcomes = revenue*(1+g)-costs*(1+c)

        a,b,c = st.columns(3)

        a.metric("Median Profit",f"{np.median(outcomes):,.0f}")
        b.metric("Positive Profit Probability",f"{np.mean(outcomes>0)*100:.1f}%")
        c.metric("Worst 5% Scenario",f"{np.percentile(outcomes,5):,.0f}")

        fig = go.Figure()
        fig.add_trace(go.Histogram(x=outcomes,nbinsx=50))
        fig.add_vline(x=0,line_dash="dash")

        fig.update_layout(
            template="plotly_dark",
            title="Simulated Profit Distribution"
        )

        st.plotly_chart(fig,use_container_width=True)

        st.caption("Simulation depends on assumptions and is not a guaranteed forecast.")

# ================= RISK ENGINE =================

elif page == "Risk Detection":

    st.title("Risk Intelligence Engine")

    financial = st.slider("Financial risk",0,100,30)
    operational = st.slider("Operational risk",0,100,30)
    market = st.slider("Market risk",0,100,30)
    management = st.slider("Management risk",0,100,30)

    risk = (
        financial*0.35+
        operational*0.25+
        market*0.25+
        management*0.15
    )

    st.metric("Combined Risk Index",f"{risk:.1f}/100")

    if risk < 30:
        st.success("Lower assessed risk")
    elif risk < 65:
        st.warning("Moderate assessed risk")
    else:
        st.error("High assessed risk")

    st.bar_chart(pd.DataFrame({
        "Risk":[financial,operational,market,management]
    },index=["Financial","Operational","Market","Management"]))

# ================= HISTORY =================

elif page == "Decision History":

    st.title("FDIS Decision Memory")

    history = pd.read_sql_query(
        "SELECT date,decision,score FROM decisions ORDER BY id DESC",
        conn
    )

    if history.empty:
        st.info("No saved decisions yet. Use Human Mind Intelligence first.")
    else:
        st.dataframe(history,use_container_width=True)

        csv = history.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Decision History",
            csv,
            "fdis_decisions.csv",
            "text/csv"
        )

st.divider()
st.caption("FDIS v2.0 | Experimental Decision Intelligence Platform")
