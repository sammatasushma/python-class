import streamlit as st
import pandas as pd
import random
import time

st.title("📈 Stock Market Price Analyzer")

stocks = {
    'irobot': 180.50,
    'dexpath': 400.30,
    'ecowax': 378.90
}

history = {k: [] for k in stocks}

for _ in range(10):
    for stock in stocks:
        change = random.uniform(-5, 5)
        stocks[stock] += change
        history[stock].append(stocks[stock])
    time.sleep(1)

df = pd.DataFrame(history)
st.subheader("Stock Price Trend")
st.line_chart(df)

st.subheader("Average Prices")
st.write(df.mean())
