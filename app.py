import pandas as pd
import streamlit as st

st.set_page_config(page_title="Customer Retention Analytics", layout="wide")
st.title("Customer Retention Analytics")

file = st.file_uploader("Upload customer data (CSV)", type="csv")

if file:
    df = pd.read_csv(file)
    st.dataframe(df.head())

    churn_col = st.selectbox("Which column marks churn?", df.columns)
    churned = df[churn_col].astype(str).str.strip().str.lower().isin(["1", "yes", "true", "churned"])

    c1, c2, c3 = st.columns(3)
    c1.metric("Customers", len(df))
    c2.metric("Churn rate", f"{churned.mean():.1%}")
    c3.metric("Retention rate", f"{1 - churned.mean():.1%}")

    group = st.selectbox("Compare churn by", [c for c in df.columns if c != churn_col])
    st.bar_chart(churned.groupby(df[group]).mean())
