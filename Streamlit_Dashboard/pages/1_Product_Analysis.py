
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Product Analysis",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Product Analysis")
st.write("Explore Flipkart product information with interactive filters.")

# Load data
file_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "Cleaned_Data",
    "flipkart_products_cleaned.csv"
)

df = pd.read_csv(file_path)

# Numeric conversion
for col in ["retail_price", "discount_price", "rating",
            "discount_percentage", "num_reviews"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Filters
st.sidebar.header("Product Filters")

category = st.sidebar.selectbox(
    "Category",
    ["All"] + sorted(df["category"].dropna().unique())
)

sub_category = st.sidebar.selectbox(
    "Sub Category",
    ["All"] + sorted(df["sub_category"].dropna().unique())
)

brand = st.sidebar.selectbox(
    "Brand",
    ["All"] + sorted(df["brand"].dropna().unique())
)

seller = st.sidebar.selectbox(
    "Seller",
    ["All"] + sorted(df["seller_name"].dropna().unique())
)

min_rating = st.sidebar.slider(
    "Minimum Rating",
    0.0, 5.0, 0.0, 0.1
)

price_min = float(df["discount_price"].min())
price_max = float(df["discount_price"].max())

price_range = st.sidebar.slider(
    "Discount Price Range",
    min_value=price_min,
    max_value=price_max,
    value=(price_min, price_max)
)

discount_range = st.sidebar.slider(
    "Discount Percentage Range",
    0.0, 100.0, (0.0, 100.0)
)

# Apply filters
filtered = df.copy()

if category != "All":
    filtered = filtered[filtered["category"] == category]

if sub_category != "All":
    filtered = filtered[filtered["sub_category"] == sub_category]

if brand != "All":
    filtered = filtered[filtered["brand"] == brand]

if seller != "All":
    filtered = filtered[filtered["seller_name"] == seller]

filtered = filtered[
    (filtered["rating"].fillna(0) >= min_rating) &
    (filtered["discount_price"].between(*price_range)) &
    (filtered["discount_percentage"].between(*discount_range))
]

# KPIs
st.subheader("Product Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Products", f"{len(filtered):,}")
c2.metric(
    "Average Rating",
    round(filtered["rating"].mean(), 2)
    if filtered["rating"].notna().any() else "N/A"
)
c3.metric(
    "Average Price",
    f"₹{filtered['discount_price'].mean():,.2f}"
    if filtered["discount_price"].notna().any() else "N/A"
)
c4.metric("Brands", filtered["brand"].nunique())

st.divider()

# Product table
st.subheader("Product Details")

search = st.text_input("Search Product Name")

if search:
    filtered = filtered[
        filtered["product_name"].str.contains(
            search, case=False, na=False
        )
    ]

st.dataframe(filtered, use_container_width=True, hide_index=True)

st.caption(f"Products displayed: {len(filtered):,}")
