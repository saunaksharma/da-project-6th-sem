import numpy as np
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


def render(data, stock_name, ticker):

    st.subheader("Project Report")
    st.markdown(
        "This page gives a final summary of the entire analysis — "
        "what data was used, what was found, and what the model results were."
    )

    st.markdown("---")

    # dataset info
    st.markdown("### Stock Analysed")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Company",       stock_name)
    c2.metric("Ticker",        ticker)
    c3.metric("Trading Days",  len(data))
    c4.metric("Date Range",    f"{data.index[0].strftime('%d %b %Y')} → {data.index[-1].strftime('%d %b %Y')}")

    st.markdown("---")

    # price summary
    st.markdown("### Price Summary")

    close = data["Close"]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Starting Price", f"₹{float(close.iloc[0]):.2f}")
    c2.metric("Ending Price",   f"₹{float(close.iloc[-1]):.2f}")
    c3.metric("Highest Price",  f"₹{float(close.max()):.2f}")
    c4.metric("Lowest Price",   f"₹{float(close.min()):.2f}")

    total_return = (float(close.iloc[-1]) - float(close.iloc[0])) / float(close.iloc[0]) * 100
    direction    = "gained" if total_return > 0 else "lost"
    st.markdown(
        f"Over this period, the stock **{direction} {abs(total_return):.2f}%** "
        f"going from ₹{float(close.iloc[0]):.2f} to ₹{float(close.iloc[-1]):.2f}."
    )

    st.markdown("---")

    # returns summary
    st.markdown("### Daily Returns Summary")
    returns = data["Returns"]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Average Daily Return", f"{float(returns.mean())*100:.3f}%")
    c2.metric("Std Deviation",        f"{float(returns.std())*100:.3f}%")
    c3.metric("Best Day",             f"+{float(returns.max())*100:.2f}%")
    c4.metric("Worst Day",            f"{float(returns.min())*100:.2f}%")

    st.markdown("---")

    # linear regression results
    st.markdown("### Linear Regression Results")

    close_vals = close.values
    days       = np.arange(len(close_vals)).reshape(-1, 1)
    split      = int(len(close_vals) * 0.8)

    try:
        model  = LinearRegression().fit(days[:split], close_vals[:split])
        y_pred = model.predict(days[split:])
        rmse   = float(np.sqrt(mean_squared_error(close_vals[split:], y_pred)))
        r2     = float(r2_score(close_vals[split:], y_pred))

        c1, c2, c3 = st.columns(3)
        c1.metric("RMSE",     f"₹{rmse:.2f}")
        c2.metric("R²",       f"{r2:.3f}")
        c3.metric("Slope",    f"₹{model.coef_[0]:.4f} / day")

        st.markdown(
            f"The model's average prediction error was **₹{rmse:.2f}**. "
            f"It explained **{r2*100:.1f}%** of the price variation in the test period."
        )
    except Exception as e:
        st.error(f"Could not compute model results: {e}")

    st.markdown("---")

    # what was done
    st.markdown("### What Was Done in This Project")

    with st.expander("1. Data Collection", expanded=True):
        st.markdown(
            f"Downloaded historical stock data for **{stock_name} ({ticker})** from Yahoo Finance "
            "using the yfinance Python library. The dataset includes Open, High, Low, Close prices "
            "and Volume for each trading day."
        )

    with st.expander("2. Feature Engineering", expanded=True):
        st.markdown(
            "Added three new columns to the dataset:  \n"
            "- **Returns** — the percentage change in closing price from one day to the next  \n"
            "- **MA_7** — 7-day moving average of the closing price  \n"
            "- **MA_21** — 21-day moving average of the closing price"
        )

    with st.expander("3. Exploratory Data Analysis", expanded=True):
        st.markdown(
            "Plotted the price history as a candlestick chart with moving averages and volume. "
            "Looked at the distribution of daily returns using a histogram. "
            "Computed summary statistics (mean, std, min, max) and a correlation heatmap."
        )

    with st.expander("4. Prediction", expanded=True):
        st.markdown(
            "Applied Linear Regression using the day number as the input feature and closing price as "
            "the target. Split the data 80/20 into training and test sets. "
            "Evaluated using RMSE and R² on the test set."
        )

    st.markdown("---")
    st.caption("Data: Yahoo Finance (NSE)  ·  Built with Streamlit and Python")
