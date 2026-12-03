
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Category Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Category Analysis")
st.write("Explore product categories and their performance.")

file_path = os.path.join(
    os.path.dirname(__file__),
    "..", "..", "Cleaned_Data",
    "flipkart_products_cleaned.csv"
)

df = pd.read_csv(file_path)

for col in ["retail_price", "discount_price",
            "discount_percentage", "rating"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Category summary
summary = df.groupby("category").agg(
    Total_Products=("product_id", "count"),
    Average_Rating=("rating", "mean"),
    Average_Price=("discount_price", "mean"),
    Average_Discount=("discount_percentage", "mean")
).reset_index()

st.subheader("Category Performance")

c1, c2, c3 = st.columns(3)

c1.metric("Total Categories", df["category"].nunique())
c2.metric("Total Products", f"{len(df):,}")
c3.metric("Average Rating", round(df["rating"].mean(), 2))

st.divider()

left, right = st.columns(2)

with left:
    fig = px.bar(
        summary,
        x="category",
        y="Total_Products",
        color="Total_Products",
        title="Products by Category",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.pie(
        summary,
        names="category",
        values="Total_Products",
        hole=0.45,
        title="Category Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

fig = px.bar(
    summary,
    x="category",
    y="Average_Rating",
    title="Average Rating by Category",
    template="plotly_white"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Category Summary Table")
st.dataframe(summary, use_container_width=True, hide_index=True)

st.subheader("Business Insights")

best = summary.loc[summary["Total_Products"].idxmax()]
st.write(
    f"• **Largest category:** {best['category']} "
    f"with {best['Total_Products']:,} products."
)

best_rating = summary.loc[summary["Average_Rating"].idxmax()]
st.write(
    f"• **Highest average rating:** {best_rating['category']} "
    f"({best_rating['Average_Rating']:.2f})."
)
