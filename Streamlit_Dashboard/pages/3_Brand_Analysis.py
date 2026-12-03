
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Brand Analysis",
    page_icon="🏷️",
    layout="wide"
)

st.title("🏷️ Brand Analysis")
st.write("Analyze brand-wise product performance.")

file_path = os.path.join(
    os.path.dirname(__file__),
    "..", "..", "Cleaned_Data",
    "flipkart_products_cleaned.csv"
)

df = pd.read_csv(file_path)

for col in ["retail_price", "discount_price",
            "discount_percentage", "rating"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["brand"] = df["brand"].fillna("Unknown")

summary = df.groupby("brand").agg(
    Total_Products=("product_id", "count"),
    Average_Rating=("rating", "mean"),
    Average_Price=("discount_price", "mean"),
    Average_Discount=("discount_percentage", "mean")
).reset_index()

summary = summary.sort_values(
    "Total_Products", ascending=False
)

st.subheader("Brand Performance")

c1, c2, c3 = st.columns(3)
c1.metric("Total Brands", df["brand"].nunique())
c2.metric("Total Products", f"{len(df):,}")
c3.metric("Average Rating", round(df["rating"].mean(), 2))

st.divider()

top_brands = summary.head(15)

left, right = st.columns(2)

with left:
    fig = px.bar(
        top_brands,
        x="brand",
        y="Total_Products",
        title="Top 15 Brands by Products",
        color="Total_Products",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.bar(
        top_brands,
        x="brand",
        y="Average_Rating",
        title="Average Rating of Top Brands",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Brand Summary Table")
st.dataframe(summary, use_container_width=True, hide_index=True)

st.subheader("Search Brand")

brand_list = sorted(df["brand"].unique())
selected_brand = st.selectbox("Select Brand", brand_list)

brand_data = df[df["brand"] == selected_brand]

st.write("Selected Brand:", selected_brand)
st.metric("Products by Brand", len(brand_data))

st.dataframe(
    brand_data[
        ["product_name", "category", "retail_price",
         "discount_price", "discount_percentage", "rating"]
    ],
    use_container_width=True,
    hide_index=True
)
