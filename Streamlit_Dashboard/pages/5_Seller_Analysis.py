
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Seller Analysis",
    page_icon="🏪",
    layout="wide"
)

st.title("🏪 Seller Analysis")
st.write("Analyze seller-wise product listings and ratings.")

file_path = os.path.join(
    os.path.dirname(__file__),
    "..", "..", "Cleaned_Data",
    "flipkart_products_cleaned.csv"
)

df = pd.read_csv(file_path)

for col in ["retail_price", "discount_price",
            "discount_percentage", "rating"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["seller_name"] = df["seller_name"].fillna("Unknown")

summary = df.groupby("seller_name").agg(
    Total_Products=("product_id", "count"),
    Average_Rating=("rating", "mean"),
    Average_Price=("discount_price", "mean"),
    Average_Discount=("discount_percentage", "mean")
).reset_index()

summary = summary.sort_values(
    "Total_Products", ascending=False
)

st.subheader("Seller Overview")

c1, c2, c3 = st.columns(3)
c1.metric("Total Sellers", df["seller_name"].nunique())
c2.metric("Total Product Listings", f"{len(df):,}")
c3.metric("Average Product Rating", round(df["rating"].mean(), 2))

st.divider()

top_sellers = summary.head(15)

left, right = st.columns(2)

with left:
    fig = px.bar(
        top_sellers,
        x="seller_name",
        y="Total_Products",
        title="Top 15 Sellers by Product Listings",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.bar(
        top_sellers,
        x="seller_name",
        y="Average_Rating",
        title="Seller-wise Average Product Rating",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Seller Summary")
st.dataframe(summary, use_container_width=True, hide_index=True)

st.subheader("Search Seller")

seller_list = sorted(df["seller_name"].unique())
selected_seller = st.selectbox("Select Seller", seller_list)

seller_data = df[df["seller_name"] == selected_seller]

st.metric("Products Listed by Selected Seller", len(seller_data))

st.dataframe(
    seller_data[
        ["product_name", "brand", "category",
         "retail_price", "discount_price", "rating"]
    ],
    use_container_width=True,
    hide_index=True
)

st.download_button(
    "Download Seller Report",
    seller_data.to_csv(index=False).encode("utf-8"),
    "seller_analysis.csv",
    "text/csv"
)

st.info(
    "Note: This analysis uses product listing data. "
    "It does not represent actual seller sales or revenue."
)
