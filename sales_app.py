import streamlit as st
import pandas as pd

# Title and subheader
st.title("Sales Dashboard")
st.subheader("Simple app to explore product sales by category")

# Create a sample DataFrame
data = {
    "Product": ["Laptop", "Shirt", "Phone", "Shoes", "Watch"],
    "Category": ["Electronics", "Clothing", "Electronics", "Footwear", "Accessories"],
    "Sales": [50000, 15000, 30000, 20000, 12000]
}

df = pd.DataFrame(data)

# Sidebar filter
st.sidebar.header("Filter Options")

selected_category = st.sidebar.selectbox(
    "Select Category",
    options=df["Category"].unique()
)

# Filter data
filtered_df = df[df["Category"] == selected_category]

# Display filtered data
st.write(f"### Showing data for: {selected_category}")
st.dataframe(filtered_df)

# Line chart for Sales
st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])