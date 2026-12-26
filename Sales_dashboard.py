# Step 1: import the libraries
import streamlit as st
import pandas as pd
import plotly.express as px

# Step 2: read the Sales sheet from the Excel file
df = pd.read_excel("Sales.xlsx", sheet_name="Sales")

# Step 3: do the calculations
total_products = df["Product"].count()
total_sales = df["Revenue"].sum()
min_sales = df["Revenue"].min()
max_sales = df["Revenue"].max()
median_sales = df["Revenue"].median()
average_sales = df["Revenue"].mean()
average_sales = round(average_sales, 2)   # keep 2 decimal places

# Step 4: show the title
st.title("Sales Dashboard")

# Step 5: show the results
st.header("Sales Summary")
st.metric("Total Products", total_products)
st.metric("Total Sales", total_sales)
st.metric("Minimum Sales", min_sales)
st.metric("Maximum Sales", max_sales)
st.metric("Median Sales", median_sales)
st.metric("Average Sales", average_sales)

# Step 6: bar chart (compare products)
st.header("Bar Chart")
bar = px.bar(df, x="Product", y="Revenue")
st.plotly_chart(bar)

# Step 7: line chart (sales over dates)
st.header("Line Chart")
line = px.line(df, x="saleDate", y="Revenue", markers=True)
st.plotly_chart(line)

# Step 8: pie chart (share of each product)
st.header("Pie Chart")
pie = px.pie(df, names="Product", values="Revenue")
st.plotly_chart(pie)

# Step 9: scatter plot (units sold vs revenue)
st.header("Scatter Plot")
scatter = px.scatter(df, x="Sale(per unit)", y="Revenue", color="Product")
st.plotly_chart(scatter)

# Step 10: histogram (how many sales fall in each range)
st.header("Histogram")
histogram = px.histogram(df, x="Revenue")
st.plotly_chart(histogram)