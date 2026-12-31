
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="FDIS - Fractal Intelligence",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background:#080b12;color:white;}
[data-testid="stSidebar"] {background:#111827;}
[data-testid="stMetric"] {
    background:#151d2b;
    border:1px solid #29364a;
    padding:15px;
    border-radius:12px;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("FDIS")
st.sidebar.caption("Fractal Decision Intelligence System")

page = st.sidebar.radio("SYSTEM MODULES", [
    "Command Center",
    "Fractal Intelligence",
    "Human Mind Analyzer",
    "Business Intelligence",
    "Future Simulator",
    "Risk Intelligence"
])

def fractal_dimension(data):
    data = np.asarray(data, dtype=float)
    if len(data) < 30:
        return None

    lengths = []
    scales = range(1, 9)

    for k in scales:
        vals = []
        for m in range(k):
            segment = data[m::k]
            if len(segment) > 1:
                vals.append(np.sum(np.abs(np.diff(segment))))
        if vals:
            lengths.append(np.mean(vals))

    if len(lengths) < 3:
        return None

    x = np.log(1 / np.array(list(scales)[:len(lengths)]))
    y = np.log(np.maximum(lengths, 1e-10))
    return float(np.polyfit(x, y, 1)[0])

def monte_carlo(revenue, costs, growth, count):
    output = []
    for _ in range(count):
        g = np.random.normal(growth / 100, 0.08)
        c = np.random.normal(0.04, 0.05)
        output.append(
            revenue * (1 + g) - costs * (1 + c)
        )
    return np.array(output)

if page == "Command Center":
    st.title("FDIS | Intelligence Command Center")
    st.caption("A unified system for pattern, decision and risk intelligence")

    a, b, c = st.columns(3)
    a.metric("System Status", "ONLINE")
    b.metric("Intelligence Engines", "5")
    c.metric("Version", "1.0")

    st.divider()
    st.subheader("Core Intelligence Architecture")

    modules = [
        ("01", "Fractal Pattern Engine", "Detect recurring structures"),
        ("02", "Human Mind Engine", "Analyze decision behaviour"),
        ("03", "Business Engine", "Understand business lifecycle"),
        ("04", "Risk Engine", "Evaluate potential losses"),
        ("05", "Future Simulator", "Explore possible outcomes")
    ]

    for num, name, desc in modules:
        with st.container(border=True):
            st.subheader(f"{num} | {name}")
            st.write(desc)

    st.info("Select an engine from the sidebar to begin.")

elif page == "Fractal Intelligence":
    st.title("Fractal Intelligence Engine")
    st.write("Analyze numerical patterns and structural complexity.")

    file = st.file_uploader("Upload historical data CSV", type=["csv"])

    if file:
        df = pd.read_csv(file)
        cols = df.select_dtypes(include=np.number).columns.tolist()

        if cols:
            col = st.selectbox("Select data column", cols)
            data = df[col].dropna().values
        else:
            st.error("No numerical data found.")
            st.stop()
    else:
        np.random.seed(42)
        data = np.cumsum(np.random.normal(0, 1, 500)) + 100
        st.info("Demo data loaded.")

    if len(data) >= 30:
        fd = fractal_dimension(data)
        volatility = np.std(np.diff(data))

        x, y = st.columns(2)
        x.metric("Estimated Fractal Dimension",
                 f"{fd:.3f}" if fd is not None else "Unavailable")
        y.metric("Volatility", f"{volatility:.3f}")

        fig = go.Figure()
        fig.add_trace(go.Scatter(y=data, name="Observed Pattern"))
        fig.update_layout(template="plotly_dark",
                          title="Pattern Structure")
        st.plotly_chart(fig, use_container_width=True)

        st.caption("Complexity measurement is exploratory, not a future prediction.")

elif page == "Human Mind Analyzer":
    st.title("Human Mind & Decision Intelligence")

    decision = st.text_area("Describe your decision")

    impact = st.slider("Potential impact", 0, 100, 50)
    confidence = st.slider("Confidence level", 0, 100, 50)
    reversibility = st.slider("Reversibility", 0, 100, 50)
    repetition = st.slider("How often have you repeated similar decisions?", 0, 100, 50)

    if st.button("Analyze Decision"):
        if not decision.strip():
            st.warning("Enter a decision first.")
        else:
            score = (
                impact * 0.35 +
                confidence * 0.30 +
                reversibility * 0.20 +
                (100 - repetition) * 0.15
            )

            st.metric("Decision Evaluation Score", f"{score:.1f}/100")
            st.write("### Analysis")
            st.write(decision)

            if score >= 70:
                st.success("Strong evaluation score. Check assumptions before acting.")
            elif score >= 40:
                st.warning("Moderate evaluation. Review possible risks.")
            else:
                st.error("Low evaluation. Consider reassessing the decision.")

            st.caption("Rule-based evaluation, not psychological diagnosis.")

elif page == "Business Intelligence":
    st.title("Business Intelligence Engine")

    revenue = st.number_input("Monthly revenue", min_value=0.0, value=100000.0)
    costs = st.number_input("Monthly expenses", min_value=0.0, value=70000.0)
    growth = st.slider("Expected monthly growth (%)", -30, 50, 5)

    profit = revenue - costs
    margin = profit / revenue * 100 if revenue else 0

    a, b = st.columns(2)
    a.metric("Current Profit", f"{profit:,.0f}")
    b.metric("Profit Margin", f"{margin:.1f}%")

    st.subheader("Business Lifecycle")
    stage = st.selectbox("Current stage", [
        "Idea", "Startup", "Early Operations",
        "Growth", "Expansion", "Maturity", "Exit"
    ])
    st.info(f"Current lifecycle stage: {stage}")

    st.write("Business growth assumption:", f"{growth}% monthly")

elif page == "Future Simulator":
    st.title("Future Scenario Simulator")

    revenue = st.number_input("Current revenue", min_value=0.0, value=100000.0)
    costs = st.number_input("Current costs", min_value=0.0, value=70000.0)
    growth = st.slider("Revenue growth assumption (%)", -30, 50, 5)
    count = st.slider("Simulation runs", 500, 10000, 3000, 500)

    if st.button("Run Simulation", type="primary"):
        if revenue <= 0:
            st.error("Revenue must be greater than zero.")
        else:
            results = monte_carlo(revenue, costs, growth, count)

            a, b, c = st.columns(3)
            a.metric("Median Profit", f"{np.median(results):,.0f}")
            b.metric("Positive Profit Probability", f"{np.mean(results > 0)*100:.1f}%")
            c.metric("Worst 5% Outcome", f"{np.percentile(results, 5):,.0f}")

            fig = go.Figure()
            fig.add_trace(go.Histogram(x=results, nbinsx=40))
            fig.add_vline(x=0, line_dash="dash")
            fig.update_layout(
                template="plotly_dark",
                title="Simulated Business Outcomes",
                xaxis_title="Possible Profit",
                yaxis_title="Scenario Frequency"
            )
            st.plotly_chart(fig, use_container_width=True)

            st.caption("Illustrative scenarios based on assumptions, not guaranteed forecasts.")

elif page == "Risk Intelligence":
    st.title("Risk Intelligence Engine")

    financial = st.slider("Financial risk", 0, 100, 30)
    operational = st.slider("Operational risk", 0, 100, 30)
    market = st.slider("Market risk", 0, 100, 30)
    management = st.slider("Management risk", 0, 100, 30)

    score = (
        financial * 0.35 +
        operational * 0.25 +
        market * 0.25 +
        management * 0.15
    )

    st.metric("Combined Risk Score", f"{score:.1f}/100")

    if score < 30:
        st.success("Lower assessed risk")
    elif score < 65:
        st.warning("Moderate assessed risk")
    else:
        st.error("Higher assessed risk")

    st.write("### Risk Breakdown")
    st.bar_chart(pd.DataFrame({
        "Risk": [financial, operational, market, management]
    }, index=["Financial", "Operational", "Market", "Management"]))

    st.caption("Scores are manually entered assessments, not validated risk predictions.")

st.divider()
st.caption("FDIS | Fractal Decision Intelligence System | Experimental Prototype")
