import streamlit as st
import pandas as pd
import os

# Page config
st.set_page_config(page_title="API Data Dashboard", layout="wide")

st.title("📊 API Data Ingestion Dashboard")

# File path
DATA_PATH = "data/processed/users.csv"

# Load data
@st.cache_data
def load_data():
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    else:
        return None

df = load_data()

# Check data
if df is None:
    st.error("No data found. Run the pipeline first.")
    st.stop()

# Sidebar filters
st.sidebar.header("🔍 Filters")

search_name = st.sidebar.text_input("Search by Name")

# Filter logic
filtered_df = df.copy()

if search_name:
    filtered_df = filtered_df[
        filtered_df["name"].str.contains(search_name, case=False)
    ]

# Metrics
st.subheader("📈 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Users", len(filtered_df))
col2.metric("Unique Usernames", filtered_df["username"].nunique())
col3.metric("Unique Emails", filtered_df["email"].nunique())

# Data table
st.subheader("📋 User Data")

st.dataframe(filtered_df, use_container_width=True)

# Show raw data option
if st.checkbox("Show Raw Data"):
    st.write(df)

st.subheader("📊 Email Domain Distribution")

df['domain'] = df['email'].apply(lambda x: x.split('@')[-1])

domain_counts = df['domain'].value_counts()

st.bar_chart(domain_counts)

st.download_button(
    label="Download CSV",
    data=filtered_df.to_csv(index=False),
    file_name="filtered_users.csv",
    mime="text/csv"
)