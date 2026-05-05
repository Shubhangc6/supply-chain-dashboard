import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv("DataCoSupplyChainDataset.csv", encoding='latin1')

# Convert date
df['order_date'] = pd.to_datetime(df['order date (DateOrders)'])
df['order_month'] = df['order_date'].dt.month

# KPIs
total_sales = df['Sales'].sum()
total_orders = df.shape[0]
avg_sales = df['Sales'].mean()

# Title
st.title("📦 Supply Chain Dashboard")

# KPI Section
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Avg Sales", f"${avg_sales:,.2f}")

# Sidebar filter
region = st.sidebar.selectbox("Select Region", df['Order Region'].unique())

filtered_df = df[df['Order Region'] == region]

# Charts
st.subheader("Sales by Region")
st.bar_chart(filtered_df.groupby('Order Region')['Sales'].sum())

st.subheader("Sales by Category")
st.bar_chart(filtered_df.groupby('Category Name')['Sales'].sum())

st.subheader("Monthly Sales")
st.line_chart(filtered_df.groupby('order_month')['Sales'].sum())