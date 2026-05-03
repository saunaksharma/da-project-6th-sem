import streamlit as st
from data import load_data, INDIAN_STOCKS, PERIOD_MAP
from tabs import overview, analysis, predict, report

st.set_page_config(
    page_title="Indian Stock Dashboard",
    page_icon="📈",
    layout="wide",
)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("📈 Indian Stock Dashboard")
    st.markdown("Pick a stock and time period to get started.")
    st.markdown("---")

    # choose from a dropdown of popular NSE stocks
    stock_name = st.selectbox("Select Stock", list(INDIAN_STOCKS.keys()))
    ticker     = INDIAN_STOCKS[stock_name]

    # or type a custom NSE ticker
    custom = st.text_input(
        "Or enter a custom NSE ticker",
        placeholder="e.g. BAJAJFINSV.NS",
        help="Add .NS at the end for NSE stocks"
    ).strip()
    if custom:
        ticker     = custom
        stock_name = custom

    period = st.selectbox("Time Period", list(PERIOD_MAP.keys()), index=3)

    st.markdown("---")
    st.markdown(f"**Selected:** {stock_name}")
    st.markdown(f"**Ticker:** `{ticker}`")
    st.caption("Data from NSE via Yahoo Finance. Updates every 5 minutes.")

# ── Load data ─────────────────────────────────────────────────────────────────
with st.spinner(f"Loading {stock_name}…"):
    data = load_data(ticker, period)

if data.empty:
    st.error(
        f"No data found for **{ticker}**. "
        "Make sure the ticker ends with `.NS` for NSE (e.g. `RELIANCE.NS`)."
    )
    st.stop()

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Overview",
    "📉 Analysis",
    "🔮 Prediction",
    "📝 Report",
])

with tab1:
    overview.render(data, stock_name)

with tab2:
    analysis.render(data)

with tab3:
    predict.render(data)

with tab4:
    report.render(data, stock_name, ticker)
