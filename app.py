import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("data/sales.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    return df

df = load_data()

st.title("Retail Sales Dashboard")

st.sidebar.header("Filters")
all_years = sorted(df["Year"].unique())
all_cats = sorted(df["Category"].unique())
years = st.sidebar.multiselect("Year", all_years, default=all_years)
cats = st.sidebar.multiselect("Category", all_cats, default=all_cats)

filtered = df[df["Year"].isin(years) & df["Category"].isin(cats)]

revenue = filtered["Sales"].sum()
orders = filtered["Order ID"].nunique()
avg_order = revenue / orders if orders else 0

c1, c2, c3 = st.columns(3)
c1.metric("Total Revenue", f"${revenue:,.0f}")
c2.metric("Total Orders", f"{orders:,}")
c3.metric("Avg Order Value", f"${avg_order:,.2f}")

monthly = filtered.groupby("Month")["Sales"].sum().reset_index()
st.plotly_chart(px.line(monthly, x="Month", y="Sales", title="Monthly Sales"))

left, right = st.columns(2)

by_cat = filtered.groupby("Category")["Sales"].sum().reset_index()
left.plotly_chart(px.bar(by_cat, x="Category", y="Sales", title="Sales by Category"))

top = filtered.groupby("Product Name")["Sales"].sum().nlargest(10).reset_index()
fig = px.bar(top, x="Sales", y="Product Name", orientation="h", title="Top 10 Products")
fig.update_layout(yaxis={"categoryorder": "total ascending"})
right.plotly_chart(fig)