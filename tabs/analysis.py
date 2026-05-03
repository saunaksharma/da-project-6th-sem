import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

BLUE  = "#3b82f6"
RED   = "#ef4444"
AMBER = "#f59e0b"
GRAY  = "#64748b"


def render(data):

    st.subheader("Data Analysis")
    st.markdown(
        "This section looks at the numbers behind the stock — "
        "how the price is distributed, how it moves day to day, "
        "and which columns are related to each other."
    )

    st.markdown("---")

    # summary statistics
    st.markdown("### Summary Statistics")
    st.markdown(
        "The table below gives a quick statistical summary of the closing price and daily returns. "
        "Mean = average, Std = how much it varies, 50% = median price."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.dataframe(
            data[["Open", "High", "Low", "Close", "Volume"]].describe().round(2),
            use_container_width=True,
        )

    with col2:
        st.dataframe(
            data[["Returns", "MA_7", "MA_21"]].describe().round(4),
            use_container_width=True,
        )

    st.markdown("---")

    # daily returns over time + histogram side by side
    st.markdown("### Daily Returns")
    st.markdown(
        "Returns show how much the price changed each day as a percentage. "
        "Most days are small moves close to 0%. Big spikes (up or down) are rare. "
        "The histogram on the right shows how spread out the returns are."
    )

    col3, col4 = st.columns(2)

    with col3:
        fig_ret = go.Figure()
        # colour each bar based on whether return was positive or negative
        colors = [BLUE if v >= 0 else RED for v in data["Returns"]]
        fig_ret.add_trace(go.Bar(
            x=data.index,
            y=data["Returns"],
            marker_color=colors,
            name="Daily Return",
        ))
        fig_ret.update_layout(
            height=300, template="plotly_white",
            yaxis_title="Return (%)",
            margin=dict(t=10, b=10),
            showlegend=False,
        )
        st.plotly_chart(fig_ret, use_container_width=True)

    with col4:
        fig_hist = px.histogram(
            data, x="Returns", nbins=40,
            color_discrete_sequence=[BLUE],
            template="plotly_white",
            labels={"Returns": "Daily Return"},
        )
        fig_hist.update_layout(
            height=300, margin=dict(t=10, b=10), showlegend=False
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    st.markdown("---")

    # MA comparison chart
    st.markdown("### Moving Averages vs Closing Price")
    st.markdown(
        "Moving averages help filter out noise. "
        "When the short-term MA (7-day) crosses above the long-term MA (21-day) it's often "
        "seen as a buy signal — and vice versa for a sell signal."
    )

    fig_ma = go.Figure()
    fig_ma.add_trace(go.Scatter(
        x=data.index, y=data["Close"],
        name="Close", line=dict(color=GRAY, width=1.2)
    ))
    fig_ma.add_trace(go.Scatter(
        x=data.index, y=data["MA_7"],
        name="MA 7", line=dict(color=AMBER, width=2)
    ))
    fig_ma.add_trace(go.Scatter(
        x=data.index, y=data["MA_21"],
        name="MA 21", line=dict(color=RED, width=2)
    ))
    fig_ma.update_layout(
        height=320, template="plotly_white",
        yaxis_title="Price (₹)",
        legend=dict(orientation="h"),
        margin=dict(t=10, b=10),
    )
    st.plotly_chart(fig_ma, use_container_width=True)

    st.markdown("---")

    # correlation heatmap
    st.markdown("### Correlation Between Columns")
    st.markdown(
        "Correlation tells us how two columns move in relation to each other. "
        "+1 means they move together, -1 means opposite, 0 means no connection. "
        "MA_7 and MA_21 are very close to Close because they are averages of it."
    )

    corr = data[["Close", "Volume", "Returns", "MA_7", "MA_21"]].corr().round(2)

    fig_heat = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        zmin=-1, zmax=1,
        template="plotly_white",
    )
    fig_heat.update_layout(height=360, margin=dict(t=10, b=10))
    st.plotly_chart(fig_heat, use_container_width=True)
