import streamlit as st
import plotly.express as px
import requests

def get_btc():
    r = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={"ids":"bitcoin","vs_currencies":"usd","include_24hr_change":"true"},
    ).json()
    return r["bitcoin"]["usd"], r["bitcoin"]["usd_24h_change"]

def wallet_snapshot(price):
    wallets = [("A钱包",60000),("B钱包",100000),("C钱包",160000)]
    out=[]
    for n,c in wallets:
        btc = c / price * 0.00001
        val = btc * price
        out.append((n,btc,c,val))
    return out

st.set_page_config(layout="wide")
st.title("BTC DCA V9 Chain Dashboard")

price, change = get_btc()
st.metric("BTC Price", price, change)

w = wallet_snapshot(price)

cols = st.columns(3)
for i,(n,b,c,v) in enumerate(w):
    with cols[i]:
        st.subheader(n)
        st.write("BTC:", b)
        st.write("Capital:", c)
        st.write("Value:", v)

labels=[x[0] for x in w]
btc=[x[1] for x in w]
cap=[x[2] for x in w]

st.plotly_chart(px.pie(names=labels, values=btc))
st.plotly_chart(px.bar(x=labels, y=cap))