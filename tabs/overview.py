import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

BLUE = "#3b82f6"
RED  = "#ef4444"
AMBER = "#f59e0b"
GRAY  = "#64748b"


def render(data, stock_name):

    st.subheader(f"{stock_name} — Price Overview")

    # four quick numbers at the top
    latest = data.iloc[-1]
    prev   = data.iloc[-2]
    change = (float(latest["Close"]) - float(prev["Close"])) / float(prev["Close"]) * 100

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Current Price", f"₹{float(latest['Close']):.2f}", f"{change:+.2f}%")
    c2.metric("Today's High",  f"₹{float(latest['High']):.2f}")
    c3.metric("Today's Low",   f"₹{float(latest['Low']):.2f}")
    c4.metric("Volume",        f"{int(latest['Volume']):,}")

    st.markdown("---")

    # candlestick chart with moving averages + volume below
    st.markdown("### Price Chart")
    st.markdown(
        "The candlestick chart shows the opening, closing, high, and low price for each day. "
        "The **7-day** and **21-day moving average** lines smooth out the daily ups and downs "
        "so you can see whether the stock is trending up or down overall."
    )

    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        row_heights=[0.72, 0.28],
        vertical_spacing=0.04,
    )

    fig.add_trace(go.Candlestick(
        x=data.index,
        open=data["Open"], high=data["High"],
        low=data["Low"],   close=data["Close"],
        name="Price",
        increasing_line_color=BLUE,
        decreasing_line_color=RED,
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=data.index, y=data["MA_7"],
        name="MA 7", line=dict(color=AMBER, width=1.8)
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=data.index, y=data["MA_21"],
        name="MA 21", line=dict(color=RED, width=1.8)
    ), row=1, col=1)

    fig.add_trace(go.Bar(
        x=data.index, y=data["Volume"],
        name="Volume", marker_color=GRAY, opacity=0.5
    ), row=2, col=1)

    fig.update_layout(
        height=450,
        template="plotly_white",
        xaxis_rangeslider_visible=False,
        legend=dict(orientation="h", y=1.02),
        margin=dict(t=10, b=10),
        yaxis=dict(title="Price (₹)"),
        yaxis2=dict(title="Volume"),
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # closing price as a simple line chart
    st.markdown("### Closing Price Over Time")

    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=data.index, y=data["Close"],
        line=dict(color=BLUE, width=2),
        fill="tozeroy",
        fillcolor="rgba(59,130,246,0.08)",
        name="Close",
    ))
    fig2.update_layout(
        height=300, template="plotly_white",
        yaxis_title="Price (₹)",
        margin=dict(t=10, b=10),
        showlegend=False,
    )
    st.plotly_chart(fig2, use_container_width=True)
