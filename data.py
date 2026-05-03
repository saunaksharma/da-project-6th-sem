import pandas as pd
import streamlit as st
import yfinance as yf

# Popular NSE stocks shown in the sidebar dropdown
INDIAN_STOCKS = {
    "Reliance Industries": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "State Bank of India": "SBIN.NS",
    "Wipro": "WIPRO.NS",
    "Bajaj Finance": "BAJFINANCE.NS",
    "Hindustan Unilever": "HINDUNILVR.NS",
    "Maruti Suzuki": "MARUTI.NS",
}

PERIOD_MAP = {
    "1 Month":  "1mo",
    "3 Months": "3mo",
    "6 Months": "6mo",
    "1 Year":   "1y",
    "2 Years":  "2y",
}


@st.cache_data(ttl=300)
def load_data(ticker: str, period: str) -> pd.DataFrame:
    yf_period = PERIOD_MAP.get(period, "1y")
    raw = yf.download(ticker, period=yf_period, auto_adjust=True, progress=False)

    if raw.empty:
        return pd.DataFrame()

    # yfinance sometimes gives multi-level columns like ('Close', 'RELIANCE.NS') — flatten them
    if isinstance(raw.columns, pd.MultiIndex):
        raw.columns = [col[0] for col in raw.columns]

    df = raw.copy()

    # daily % change in price
    df["Returns"] = df["Close"].pct_change()

    # 7-day and 21-day moving averages to show short and medium term trend
    df["MA_7"]  = df["Close"].rolling(7).mean()
    df["MA_21"] = df["Close"].rolling(21).mean()

    df.dropna(inplace=True)
    return df
