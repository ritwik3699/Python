# stock_ai_tool.py

import streamlit as st
import pandas as pd
import requests
from bs4 import BeautifulSoup
from prophet import Prophet
import yfinance as yf

# ---------------------- Shareholding Scraper ----------------------
def get_shareholding_data(stock_symbol):
    url = f"https://www.screener.in/company/{stock_symbol}/consolidated/"
    res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(res.text, 'html.parser')

    holdings = {}
    try:
        table = soup.find("table", {"class": "ranges-table"})
        rows = table.find_all("tr")
        for row in rows:
            cols = row.find_all("td")
            if len(cols) >= 2:
                key = cols[0].text.strip().lower()
                val = cols[1].text.strip().replace('%', '')
                holdings[key] = float(val) if val else 0.0
    except:
        return None
    return holdings


def is_high_quality_stock(holdings):
    if not holdings:
        return False
    return (
        holdings.get("promoters", 0) > 60 and
        holdings.get("fiis", 0) > 10 and
        holdings.get("diis", 0) > 10 and
        holdings.get("public", 100) < 3
    )

# ---------------------- AI Price Prediction ----------------------
def fetch_stock_data(symbol):
    try:
        df = yf.download(symbol + ".NS", period="1y", interval="1d")
        df = df.reset_index()
        return df[['Date', 'Close']].rename(columns={"Date": "ds", "Close": "y"})
    except:
        return None


def predict_prices(df):
    model = Prophet()
    model.fit(df)
    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)
    return forecast[['ds', 'yhat']].tail(30)

# ---------------------- Streamlit App ----------------------
st.set_page_config(page_title="Stock AI Screener", layout="centered")
st.title("📈 Smart Stock AI Screener")

stock_input = st.text_input("Enter Stock Symbol (e.g., TCS, INFY, RELIANCE):")

if stock_input:
    with st.spinner('Fetching and analyzing data...'):
        share_data = get_shareholding_data(stock_input.upper())
        df = fetch_stock_data(stock_input.upper())

    if share_data and is_high_quality_stock(share_data):
        st.success(f"{stock_input.upper()} meets the high-quality filter ✅")

        st.subheader("🔍 Shareholding Pattern")
        st.write(share_data)

        if df is not None:
            st.subheader("📉 30-Day AI Price Prediction")
            prediction = predict_prices(df)
            st.line_chart(prediction.set_index('ds'))
        else:
            st.error("Failed to fetch stock price data.")
    else:
        st.warning("This stock does not meet the high promoter/institution holding criteria or data is unavailable.")