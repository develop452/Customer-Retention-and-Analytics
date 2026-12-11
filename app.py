import pandas as pd
import streamlit as st
# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Customer Retention Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #F4F6FC;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101B3C, #25265B);
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 4px;
}
.subtitle {
    color: #64748B;
    font-size: 16px;
    margin-bottom: 25px;
}
.metric-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.05);
}
.metric-label {
    color: #64748B;
    font-size: 14px;
}
.metric-value {
    color: #172554;
    font-size: 30px;
    font-weight: 800;
}
.section-title {
    color: #172554;
    font-size: 22px;
    font-weight: 700;
    margin-top: 22px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("# 📊 RetainIQ")
st.sidebar.markdown("""
<div style="
    color: #DCE6FF;
    font-size: 16px;
    font-weight: 800;
    letter-spacing: 0.5px;
    margin-top: 5px;
">
    Customer Intelligence Platform
</div>
""", unsafe_allow_html=True)
st.sidebar.divider()

st.sidebar.markdown("### Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Customer Data", "Churn Analysis"]
)

st.sidebar.divider()
st.sidebar.markdown("""
<div style="
    background-color: #293765;
    padding: 14px;
    border-radius: 10px;
    color: white;
    font-size: 14px;">
    📁 Upload your customer CSV file to begin.
</div>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">Customer Retention Dashboard</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Understand customer behaviour. '
    'Monitor churn. Improve retention.</div>',
    unsafe_allow_html=True
)

# ---------------- FILE UPLOAD ----------------
file = st.file_uploader(
    "📁 Upload Customer Dataset",
    type=["csv"]
)

if file is not None:
    try:
        df = pd.read_csv(file)

        if df.empty:
            st.warning("The uploaded CSV file is empty.")
            st.stop()

        st.success(f"Successfully loaded {len(df):,} customer records.")

        # ---------------- CHURN COLUMN ----------------
        churn_col = st.selectbox(
            "Select the column that identifies churn",
            df.columns
        )

        churned = (
            df[churn_col]
            .astype(str)
            .str.strip()
            .str.lower()
            .isin(["1", "yes", "true", "churned"])
        )

        churn_rate = churned.mean()
        retention_rate = 1 - churn_rate

        # ---------------- NAVIGATION PAGES ----------------
        if page == "Dashboard":

            st.markdown('<div class="section-title">Business Overview</div>',
                        unsafe_allow_html=True)

            c1, c2, c3 = st.columns(3)

            with c1:
                st.markdown(
                    f'<div class="metric-card">'
                    f'<div class="metric-label">Total Customers</div>'
                    f'<div class="metric-value">{len(df):,}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )

            with c2:
                st.markdown(
                    f'<div class="metric-card">'
                    f'<div class="metric-label">Churn Rate</div>'
                    f'<div class="metric-value" style="color:#DC4C64;">'
                    f'{churn_rate:.1%}</div></div>',
                    unsafe_allow_html=True
                )

            with c3:
                st.markdown(
                    f'<div class="metric-card">'
                    f'<div class="metric-label">Retention Rate</div>'
                    f'<div class="metric-value" style="color:#15966A;">'
                    f'{retention_rate:.1%}</div></div>',
                    unsafe_allow_html=True
                )

            st.markdown('<div class="section-title">Retention Insights</div>',
                        unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Customer Distribution")
                distribution = pd.DataFrame({
                    "Customer Status": ["Retained", "Churned"],
                    "Customers": [
                        int((~churned).sum()),
                        int(churned.sum())
                    ]
                }).set_index("Customer Status")
                st.bar_chart(distribution)

            with col2:
                st.subheader("Retention Summary")
                st.metric("Retained Customers", f"{(~churned).sum():,}")
                st.metric("Churned Customers", f"{churned.sum():,}")
                st.progress(float(retention_rate))

        elif page == "Customer Data":

            st.markdown('<div class="section-title">Customer Records</div>',
                        unsafe_allow_html=True)

            st.write("Explore the uploaded customer dataset.")
            st.dataframe(df, use_container_width=True)

            st.download_button(
                "⬇️ Download Customer Data",
                data=df.to_csv(index=False),
                file_name="customer_data.csv",
                mime="text/csv"
            )

        elif page == "Churn Analysis":

            st.markdown('<div class="section-title">Churn Analysis</div>',
                        unsafe_allow_html=True)

            possible_groups = [
                c for c in df.columns
                if c != churn_col
            ]

            if possible_groups:
                group = st.selectbox(
                    "Compare churn by customer category",
                    possible_groups
                )

                analysis = (
                    pd.DataFrame({
                        "Category": df[group].fillna("Unknown").astype(str),
                        "Churn": churned.astype(int)
                    })
                    .groupby("Category")["Churn"]
                    .mean()
                    .sort_values(ascending=False)
                )

                st.subheader(f"Churn Rate by {group}")
                st.bar_chart(analysis)

                st.caption("Values represent the proportion of churned customers in each category.")
            else:
                st.info("No additional columns are available for comparison.")

    except Exception as e:
        st.error(f"Unable to process this CSV file: {e}")

else:
    st.info("👆 Upload a customer CSV file to explore your retention dashboard.")

    st.markdown("### What you can explore")
    c1, c2, c3 = st.columns(3)

    c1.info("📈 **Business Overview**\n\nMonitor customer and retention metrics.")
    c2.info("👥 **Customer Data**\n\nExplore and download customer records.")
    c3.info("📊 **Churn Analysis**\n\nCompare churn across customer groups.")

st.sidebar.caption("Customer Retention Analytics | Version 2.0")
