
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Flipkart Product Analytics",
    page_icon="🛒",
    layout="wide"
)

st.title("Flipkart Product Analytics Dashboard")
st.subheader("Product Performance & Business Intelligence")

file_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "Cleaned_Data",
    "flipkart_products_cleaned.csv"
)

df = pd.read_csv(file_path)

st.sidebar.header("Filters")

categories = ["All"] + sorted(df["category"].dropna().unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)

if selected_category != "All":
    df = df[df["category"] == selected_category]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Products", f"{len(df):,}")
col2.metric("Average Rating", round(df["rating"].mean(), 2))
col3.metric("Average Discount", str(round(df["discount_percentage"].mean(), 2)) + "%")
col4.metric("Total Brands", df["brand"].nunique())

st.divider()

st.subheader("Category Wise Product Analysis")
category_data = df["category"].value_counts()
st.bar_chart(category_data)

st.subheader("Top 10 Brands")
brand_data = df["brand"].value_counts().head(10)
st.bar_chart(brand_data)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Stock Status")
    st.bar_chart(df["stock_status"].value_counts())

with col2:
    st.subheader("Rating Distribution")
    st.bar_chart(df["rating_category"].value_counts())

st.subheader("Product Details")
st.dataframe(df, use_container_width=True)

st.caption("Flipkart Product Analytics & Business Intelligence Project")
