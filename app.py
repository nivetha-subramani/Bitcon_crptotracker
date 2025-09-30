import streamlit as st
import pandas as pd
import plotly.express as px
from utils.crypto_api import get_crypto_data, COINS
from utils.fetch_news import get_crypto_news

# ----------- STREAMLIT CONFIG -----------
st.set_page_config(
    page_title="Crypto Portfolio Analyzer",
    layout="wide"
)

# ----------- CUSTOM CSS -----------
st.markdown("""
    <style>
    /* Animated Gradient Background */
    body {
        background: linear-gradient(-45deg, #000000, #1f1f1f, #0044cc, #ffd700, #008000, #555555);
        background-size: 400% 400%;
        animation: gradientMove 15s ease infinite;
        color: white;
    }
    @keyframes gradientMove {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* News Ticker *//* News Ticker Styling */
.ticker-container {
    width: 100%;
    overflow: hidden;
    background: rgba(0, 0, 0, 0.7);
    padding: 10px;
    border-radius: 8px;
    margin-bottom: 20px;
}

.ticker {
    display: inline-block;
    white-space: nowrap;
    /* Increased duration for smooth slow scrolling */
    animation: tickerMove 80s linear infinite;
    color: #00d4ff;
}

.ticker span {
    display: inline-block;
    padding: 0 50px;
    font-size: 16px;
    font-weight: bold;
}

/* Smooth movement of news */
@keyframes tickerMove {
    0% { transform: translateX(100%); }
    100% { transform: translateX(-100%); }
}

/* Pause ticker when hovering */
.ticker:hover {
    animation-play-state: paused;
}

""", unsafe_allow_html=True)

# ----------- HEADER -----------
st.title("💹 Crypto Portfolio Analyzer")
st.markdown("Choose coins and adjust the time range to explore market trends and news sentiment.")

# ----------- SIDEBAR -----------
selected_coin = st.sidebar.selectbox("Select Cryptocurrency", list(COINS.keys()))
days = st.sidebar.slider("Select Time Range (days)", min_value=1, max_value=90, value=30)

# ----------- FETCH & DISPLAY CHARTS -----------
@st.cache_data(ttl=300)
def fetch_data_cached(coin, days):
    return get_crypto_data(coin, days)

prices = fetch_data_cached(COINS[selected_coin], days)

if prices:
    df = pd.DataFrame(prices, columns=["Timestamp", "Price"])
    df["Timestamp"] = pd.to_datetime(df["Timestamp"], unit="ms")

    st.subheader(f"{selected_coin} Price Trend")
    fig = px.line(df, x="Timestamp", y="Price", title=f"{selected_coin} Price Over Last {days} Days", template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

    # Pie chart: Last day vs First day price
    st.subheader(f"{selected_coin} Opening vs Closing Price")
    pie_data = {
        "Label": ["Opening Price", "Closing Price"],
        "Value": [df["Price"].iloc[0], df["Price"].iloc[-1]]
    }
    pie_df = pd.DataFrame(pie_data)
    pie_fig = px.pie(pie_df, names="Label", values="Value", title=f"{selected_coin} Price Distribution", template="plotly_dark")
    st.plotly_chart(pie_fig, use_container_width=True)
else:
    st.error("❌ Failed to fetch any cryptocurrency data. Please try again later.")

# ----------- NEWS SECTION -----------
st.subheader("📰 Latest Crypto News")
news_articles = get_crypto_news()

if news_articles:
    news_html = '<div class="ticker-container"><div class="ticker">'
    for article in news_articles:
        title = article.get("title", "No title")
        url = article.get("url", "#")
        news_html += f'<span><a href="{url}" target="_blank" style="color:#00d4ff;text-decoration:none;">{title}</a></span>'
    news_html += '</div></div>'
    st.markdown(news_html, unsafe_allow_html=True)
else:
    st.warning("No news articles found. Check your API key or internet connection.")
