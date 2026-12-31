
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime

st.set_page_config(
    page_title="FDIS | Fractal Decision Intelligence",
    page_icon="🧠",
    layout="wide"
)

# ---------------- CONFIGURATION ----------------

st.markdown("""
<style>
.stApp {background-color:#0b0e14;color:#e8edf5;}
[data-testid="stMetric"] {
    background:#151b27;
    border:1px solid #293244;
    padding:15px;
    border-radius:12px;
}
section[data-testid="stSidebar"] {background:#111722;}
h1,h2,h3 {color:#e8edf5;}
</style>
""", unsafe_allow_html=True)

# ---------------- FRACTAL ENGINE ----------------

def higuchi_dimension(series, kmax=8):
    x = np.asarray(series, dtype=float)
    x = x[np.isfinite(x)]

    if len(x) < 30 or np.std(x) == 0:
        return None

    lengths = []

    for k in range(1, min(kmax, len(x)//4) + 1):
        values = []

        for m in range(k):
            idx = np.arange(m, len(x), k)
            if len(idx) < 2:
                continue

            length = np.sum(np.abs(np.diff(x[idx])))
            norm = (len(x) - 1) / ((len(idx) - 1) * k)
            values.append(length * norm)

        if values:
            lengths.append((k, np.mean(values)))

    if len(lengths) < 3:
        return None

    ks = np.array([a for a, b in lengths])
    ls = np.array([b for a, b in lengths])

    valid = ls > 0
    if valid.sum() < 3:
        return None

    slope = np.polyfit(np.log(1 / ks[valid]),
                       np.log(ls[valid]), 1)[0]

    return float(np.clip(slope, 0, 2))


def calculate_volatility(series):
    returns = np.diff(series) / np.maximum(
        np.abs(series[:-1]), 1e-9
    )
    if len(returns) == 0:
        return 0
    return float(np.std(returns) * 100)


def analyze_series(series):
    x = np.asarray(series, dtype=float)
    x = x[np.isfinite(x)]

    if len(x) < 30:
        return None

    fd = higuchi_dimension(x)
    volatility = calculate_volatility(x)

    trend = np.polyfit(np.arange(len(x)), x, 1)[0]
    movement = "Uptrend" if trend > 0 else "Downtrend"

    returns = np.diff(x)
    if len(returns) > 1:
        positive = np.mean(returns > 0)
    else:
        positive = 0.5

    return {
        "Fractal Dimension": fd,
        "Volatility (%)": volatility,
        "Direction": movement,
        "Positive Movement (%)": float(positive * 100)
    }


# ---------------- SIMULATION ENGINE ----------------

def simulate_business(revenue, costs, growth, simulations=3000):
    profit = revenue - costs
    margin = profit / max(revenue, 1)

    results = []

    for _ in range(simulations):
        monthly_growth = np.random.normal(
            growth / 100, 0.08
        )
        cost_change = np.random.normal(0.04, 0.05)

        future_revenue = revenue * (1 + monthly_growth)
        future_cost = costs * (1 + cost_change)

        results.append(future_revenue - future_cost)

    return np.array(results), margin


# ---------------- DECISION ENGINE ----------------

def decision_score(impact, confidence, reversibility, frequency):
    score = (
        impact * 0.35 +
        confidence * 0.30 +
        reversibility * 0.20 +
        frequency * 0.15
    )
    return round(score, 2)


# ---------------- SIDEBAR ----------------

st.sidebar.title("🧠 FDIS")
st.sidebar.caption("Fractal Decision Intelligence System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Fractal Analyzer",
        "Human Decision Analyzer",
        "Business Risk Simulator",
        "About FDIS"
    ]
)

st.sidebar.divider()
st.sidebar.caption("FDIS Prototype v1.0")


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("🧠 FDIS Intelligence Dashboard")
    st.write("Fractal patterns, decisions and future scenario analysis.")

    c1, c2, c3 = st.columns(3)

    c1.metric("System", "ONLINE")
    c2.metric("Analysis Engines", "3")
    c3.metric("Simulation Engine", "READY")

    st.divider()

    st.subheader("System Architecture")

    cols = st.columns(4)

    modules = [
        ("01", "Fractal Engine"),
        ("02", "Mind Analyzer"),
        ("03", "Risk Engine"),
        ("04", "Future Simulator")
    ]

    for col, (num, name) in zip(cols, modules):
        with col:
            st.markdown(f"### {num}")
            st.info(name)

    st.subheader("Start Analysis")

    st.write(
        "Select an engine from the sidebar to begin "
        "an analysis. Results are experimental estimates, "
        "not guaranteed predictions."
    )


# ---------------- FRACTAL ANALYZER ----------------

elif page == "Fractal Analyzer":

    st.title("🔬 Fractal Pattern Analyzer")

    st.write(
        "Upload numerical time-series data to examine "
        "complexity, volatility and repeated structure."
    )

    uploaded = st.file_uploader(
        "Upload CSV file",
        type=["csv"]
    )

    if uploaded:
        df = pd.read_csv(uploaded)
        st.write("Uploaded data preview")
        st.dataframe(df.head())

        numeric_cols = df.select_dtypes(
            include=np.number
        ).columns.tolist()

        if numeric_cols:
            column = st.selectbox(
                "Select numerical column",
                numeric_cols
            )
            series = df[column].dropna().values
        else:
            st.error("CSV mein numerical column nahi mila.")
            st.stop()

    else:
        st.info("Demo data use ho raha hai.")
        np.random.seed(42)
        series = np.cumsum(
            np.random.normal(0, 1, 500)
        ) + 100

    if len(series) < 30:
        st.warning("Analysis ke liye kam az kam 30 observations chahiye.")
        st.stop()

    result = analyze_series(series)

    if result:
        a, b, c = st.columns(3)

        a.metric(
            "Fractal Dimension",
            "N/A" if result["Fractal Dimension"] is None
            else f'{result["Fractal Dimension"]:.3f}'
        )

        b.metric(
            "Volatility",
            f'{result["Volatility (%)"]:.2f}%'
        )

        c.metric("Direction", result["Direction"])

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            y=series,
            mode="lines",
            name="Time Series"
        ))

        fig.update_layout(
            template="plotly_dark",
            title="Time Series Pattern",
            xaxis_title="Observation",
            yaxis_title="Value"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Analysis Interpretation")

        fd = result["Fractal Dimension"]

        if fd is not None:
            if fd < 1.2:
                st.success("Relatively smooth structure detected.")
            elif fd < 1.6:
                st.info("Moderate complexity detected.")
            else:
                st.warning("High complexity detected.")

        st.caption(
            "Fractal dimension is an estimate dependent on "
            "data length, scaling and noise. It is not a "
            "standalone prediction of future movement."
        )


# ---------------- HUMAN DECISION ANALYZER ----------------

elif page == "Human Decision Analyzer":

    st.title("🧠 Human Decision Analyzer")

    st.write(
        "Evaluate a decision using impact, confidence, "
        "reversibility and repetition."
    )

    decision = st.text_area(
        "Describe your decision",
        placeholder="Example: I want to invest in a new business."
    )

    impact = st.slider("Expected positive impact", 0, 100, 50)
    confidence = st.slider("Confidence in this decision", 0, 100, 50)
    reversibility = st.slider("Can this decision be reversed?", 0, 100, 50)
    frequency = st.slider("How often have you made similar decisions?", 0, 100, 50)

    if st.button("Analyze Decision", type="primary"):

        if not decision.strip():
            st.warning("Please describe your decision first.")

        else:
            score = decision_score(
                impact, confidence, reversibility, frequency
            )

            st.metric("Decision Score", f"{score}/100")

            if score >= 70:
                st.success("High evaluation score. Review assumptions before acting.")
            elif score >= 40:
                st.warning("Moderate evaluation score. More information may help.")
            else:
                st.error("Low evaluation score. Consider delaying and reassessing.")

            st.write("### Decision Breakdown")

            st.json({
                "Decision": decision,
                "Impact": impact,
                "Confidence": confidence,
                "Reversibility": reversibility,
                "Repetition": frequency,
                "Evaluation Score": score
            })

            st.caption(
                "This is a transparent heuristic score, "
                "not a psychological diagnosis or AI prediction."
            )


# ---------------- BUSINESS SIMULATOR ----------------

elif page == "Business Risk Simulator":

    st.title("📊 Business Risk & Future Simulator")

    st.write(
        "Simulate possible one-month business profit "
        "outcomes using Monte Carlo scenarios."
    )

    col1, col2 = st.columns(2)

    with col1:
        revenue = st.number_input(
            "Current monthly revenue",
            min_value=0.0,
            value=100000.0
        )

        costs = st.number_input(
            "Current monthly costs",
            min_value=0.0,
            value=70000.0
        )

    with col2:
        growth = st.slider(
            "Expected monthly revenue growth (%)",
            -30, 50, 5
        )

        simulations = st.slider(
            "Number of simulations",
            500, 10000, 3000, step=500
        )

    if st.button("Run Future Simulation", type="primary"):

        if revenue <= 0:
            st.error("Revenue must be greater than zero.")

        else:
            results, margin = simulate_business(
                revenue, costs, growth, simulations
            )

            positive_probability = np.mean(results > 0) * 100

            st.subheader("Simulation Results")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Current Profit",
                f"{revenue - costs:,.0f}"
            )

            c2.metric(
                "Chance of Positive Profit",
                f"{positive_probability:.1f}%"
            )

            c3.metric(
                "Median Simulated Profit",
                f"{np.median(results):,.0f}"
            )

            fig = go.Figure()

            fig.add_trace(go.Histogram(
                x=results,
                nbinsx=45,
                name="Simulated Profit"
            ))

            fig.add_vline(
                x=0,
                line_dash="dash",
                annotation_text="Break-even"
            )

            fig.update_layout(
                template="plotly_dark",
                title="Possible Future Profit Distribution",
                xaxis_title="Profit",
                yaxis_title="Number of Simulations"
            )

            st.plotly_chart(fig, use_container_width=True)

            st.write("### Risk Assessment")

            if positive_probability >= 80:
                st.success("Most simulated scenarios show positive profit.")
            elif positive_probability >= 50:
                st.warning("Results show meaningful business uncertainty.")
            else:
                st.error("Many simulated scenarios show a loss.")

            st.write({
                "Worst 5% Scenario": round(np.percentile(results, 5), 2),
                "Median Scenario": round(np.median(results), 2),
                "Best 5% Scenario": round(np.percentile(results, 95), 2)
            })

            st.caption(
                "Illustrative simulation only. Results depend on "
                "assumed growth and cost distributions. They are "
                "not forecasts or guarantees."
            )


# ---------------- ABOUT ----------------

elif page == "About FDIS":

    st.title("About FDIS")

    st.markdown("""
    **FDIS — Fractal Decision Intelligence System**

    FDIS is an experimental platform designed to explore
    patterns in human decisions, business performance and
    numerical time-series data.

    ### Core engines

    - Fractal Pattern Analysis
    - Human Decision Evaluation
    - Business Risk Simulation
    - Monte Carlo Scenario Analysis

    ### Future development

    - Real AI and machine learning models
    - Historical pattern learning
    - Multi-timeframe analysis
    - Advanced business lifecycle modelling
    - FTI Fractal Trading Intelligence integration
    - Secure user accounts and saved analysis

    **Important:** This prototype uses mathematical calculations
    and transparent rules. It is not yet a trained AI system.
    """)
