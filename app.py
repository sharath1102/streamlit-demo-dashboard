import streamlit as st
import pandas as pd
import numpy as np

# Title
st.title("📊 Mini Dashboard Example")

# Sidebar for filters
st.sidebar.header("Filter Options")
num_rows = st.sidebar.slider("Number of rows", 5, 50, 10)
chart_type = st.sidebar.selectbox("Select chart type", ["Line", "Bar"])

# Sample dataset
df = pd.DataFrame(
    np.random.randn(num_rows, 3),
    columns=["A", "B", "C"]
)

# Show table
st.subheader("Generated Data")
st.dataframe(df)

# Show chart
st.subheader(f"{chart_type} Chart")
if chart_type == "Line":
    st.line_chart(df)
else:
    st.bar_chart(df)

# Summary stats
st.subheader("Summary Statistics")
st.write(df.describe())
