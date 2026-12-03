
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Pricing & Discount Analysis",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Pricing & Discount Analysis")
st.write("Analyze product prices and discount strategies.")

file_path = os.path.join(
    os.path.dirname(__file__),
    "..", "..", "Cleaned_Data",
    "flipkart_products_cleaned.csv"
)

df = pd.read_csv(file_path)

for col in ["retail_price", "discount_price",
            "discount_percentage", "discount_amount"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["retail_price", "discount_price"])

c1, c2, c3, c4 = st.columns(4)

c1.metric("Average Retail Price", f"₹{df['retail_price'].mean():,.2f}")
c2.metric("Average Selling Price", f"₹{df['discount_price'].mean():,.2f}")
c3.metric("Average Discount", f"{df['discount_percentage'].mean():.2f}%")
c4.metric("Maximum Discount", f"{df['discount_percentage'].max():.2f}%")

st.divider()

st.subheader("Price Analysis")

left, right = st.columns(2)

with left:
    fig = px.histogram(
        df,
        x="retail_price",
        nbins=40,
        title="Retail Price Distribution",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.histogram(
        df,
        x="discount_price",
        nbins=40,
        title="Selling Price Distribution",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Discount Analysis")

fig = px.histogram(
    df,
    x="discount_percentage",
    nbins=30,
    title="Discount Percentage Distribution",
    template="plotly_white"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Retail Price vs Selling Price")

fig = px.scatter(
    df.sample(min(2000, len(df)), random_state=42),
    x="retail_price",
    y="discount_price",
    color="discount_percentage",
    title="Retail Price vs Selling Price",
    template="plotly_white"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Discount Range Filter")

min_discount = float(df["discount_percentage"].min())
max_discount = float(df["discount_percentage"].max())

discount_range = st.slider(
    "Select Discount Percentage",
    min_value=min_discount,
    max_value=max_discount,
    value=(min_discount, max_discount)
)

filtered = df[
    df["discount_percentage"].between(
        discount_range[0], discount_range[1]
    )
]

st.write("Products in selected discount range:", len(filtered))

st.dataframe(
    filtered[
        ["product_name", "brand", "retail_price",
         "discount_price", "discount_percentage"]
    ].head(500),
    use_container_width=True,
    hide_index=True
)

st.download_button(
    "Download Filtered Data CSV",
    filtered.to_csv(index=False).encode("utf-8"),
    "filtered_pricing_data.csv",
    "text/csv"
)
