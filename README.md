# Indian Stock Market Analytics Dashboard

A Streamlit dashboard for looking at the price history of NSE-listed stocks: charts, summary statistics, and a simple Linear Regression trend line. Made as my 6th semester data analytics project.

Price data is downloaded live from Yahoo Finance with `yfinance` (NSE tickers end in `.NS`, e.g. `RELIANCE.NS`).

## What's in it

**Sidebar:** pick one of 10 large NSE stocks (Reliance, TCS, Infosys, HDFC Bank and others) or type any NSE ticker, and choose a period from 1 month to 2 years.

**Overview tab**
- Latest price with the day's change, day high, day low and volume
- Candlestick chart with 7-day and 21-day moving averages, plus a volume chart

**Analysis tab**
- Summary statistics (`describe()`) for prices, volume, returns and moving averages
- Daily returns over time and a histogram of returns
- Price against the two moving averages
- Correlation heatmap of close price, volume, returns and the moving averages

**Prediction tab**
- Fits a Linear Regression of closing price on day number using the first 80% of days, then predicts the last 20%
- Chart of training data, actual price and predicted price
- RMSE, R² and the slope (rupees per trading day), each explained in plain words

**Report tab:** a written summary of the chosen stock: data used, price and returns summary, and the model results.

This is a learning project. A straight line on day number only shows the overall trend. It is not a trading tool.

## Tech stack

Python, Streamlit, yfinance, pandas, NumPy, Plotly, scikit-learn.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Opens at http://localhost:8501. Needs an internet connection to fetch prices. Downloads are cached for 5 minutes.

## Project structure

```
app.py            sidebar, data loading, the four tabs
data.py           stock list, period options, load_data() (download, clean, add returns and moving averages)
tabs/overview.py  price cards, candlestick and volume charts
tabs/analysis.py  statistics, returns, moving averages, correlation heatmap
tabs/predict.py   Linear Regression model and its metrics
tabs/report.py    written project report
PROJECT_EXPLANATION.txt   longer explanation of every file and concept
```
