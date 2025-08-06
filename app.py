import streamlit as st
import pandas as pd
from utils import get_all_prices

st.set_page_config("BestBuy Comparator", layout="wide")
st.title("🛍️ BestBuy: Price & Quality Comparator")

query = st.text_input("Enter product to compare:")
if query:
    with st.spinner("Fetching deals..."):
        data = get_all_prices(query)
    if data:
        df = pd.DataFrame(data)
        df["Price"] = df["Price"].astype(float)
        cheapest = df[df["Price"] == df["Price"].min()].iloc[0]
        st.subheader("✅ Cheapest Deal")
        st.write(cheapest)
        st.divider()
        st.subheader("All Results")
        st.dataframe(df[["Website", "Product", "Price", "Rating", "URL"]])
    else:
        st.warning("No results found")
