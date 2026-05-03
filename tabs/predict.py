import numpy as np
import plotly.graph_objects as go
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

BLUE  = "#3b82f6"
RED   = "#ef4444"
AMBER = "#f59e0b"


def render(data):

    st.subheader("Price Prediction — Linear Regression")
    st.markdown(
        "Linear Regression is one of the most basic prediction techniques in data analytics. "
        "It fits a straight line through the data. Here we use the **day number** (0, 1, 2, 3 …) "
        "as the input and the **closing price** as the output. "
        "The model learns the slope (how much the price changes per day) and the intercept."
    )

    st.markdown("---")

    close = data["Close"].values
    days  = np.arange(len(close)).reshape(-1, 1)

    # 80% for training, 20% for testing
    split = int(len(close) * 0.8)

    X_train, X_test = days[:split],  days[split:]
    y_train, y_test = close[:split], close[split:]

    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    rmse = float(np.sqrt(mean_squared_error(y_test, y_pred)))
    r2   = float(r2_score(y_test, y_pred))

    # chart
    st.markdown("### Actual vs Predicted Price")
    st.markdown(
        "The blue line is the training data the model learned from. "
        "The orange line is the actual test period price, "
        "and the red dashed line is what the model predicted for that same period."
    )

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=data.index[:split], y=y_train,
        name="Training data",
        line=dict(color=BLUE, width=2),
    ))
    fig.add_trace(go.Scatter(
        x=data.index[split:], y=y_test,
        name="Actual price (test)",
        line=dict(color=AMBER, width=2),
    ))
    fig.add_trace(go.Scatter(
        x=data.index[split:], y=y_pred,
        name="Model prediction",
        line=dict(color=RED, width=2, dash="dash"),
    ))
    fig.update_layout(
        height=380, template="plotly_white",
        yaxis_title="Price (₹)",
        legend=dict(orientation="h"),
        margin=dict(t=10, b=10),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # results
    st.markdown("### Model Results")

    c1, c2, c3 = st.columns(3)
    c1.metric("RMSE",      f"₹{rmse:.2f}")
    c2.metric("R² Score",  f"{r2:.3f}")
    c3.metric("Slope",     f"₹{model.coef_[0]:.4f} per day")

    st.markdown(
        f"- **RMSE ₹{rmse:.2f}** — on average the prediction was off by ₹{rmse:.2f} from the actual price."
    )
    st.markdown(
        f"- **R² = {r2:.3f}** — this means the model explains {r2*100:.1f}% of the variation in price. "
        f"A score of 1.0 would be a perfect prediction."
    )
    st.markdown(
        f"- **Slope = ₹{model.coef_[0]:.4f}** — the model estimates the price "
        f"{'increases' if model.coef_[0] > 0 else 'decreases'} by ₹{abs(model.coef_[0]):.4f} each trading day on average."
    )

    st.markdown("---")

    # train vs test split info
    st.markdown("### Train / Test Split")
    st.markdown(
        f"Total data points: **{len(close)}** trading days  \n"
        f"Training set: **{split} days** (first 80%) — used to fit the model  \n"
        f"Test set: **{len(close) - split} days** (last 20%) — used to evaluate it"
    )

    st.info(
        "Linear Regression works best when the stock has a clear upward or downward trend. "
        "If the price moved sideways or reversed direction during the test period, "
        "the RMSE will be higher and the prediction line won't follow the actual price closely."
    )
