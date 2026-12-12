import pandas as pd
import streamlit as st
import plotly.express as px
# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Customer Retention Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM DESIGN ----------------

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color:  #F9E7B0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #315B9A, #4778B8);
}
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Main heading */
.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #315B9A;
    margin-bottom: 4px;
}
.subtitle {
    color: #64748B;
    font-size: 16px;
    margin-bottom: 25px;
}

/* KPI cards */
.metric-card {
    background: #FFFAEB;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E8D69E;
    box-shadow: 0 3px 12px rgba(49, 91, 154, 0.08);
}
.metric-label {
    color: #64748B;
    font-size: 14px;
}
.metric-value {
    color: #315B9A;
    font-size: 30px;
    font-weight: 800;
}

/* Section headings */
.section-title {
    color: #315B9A;
    border-left: 5px solid #D9A928;
    padding-left: 10px;
    font-size: 22px;
    font-weight: 700;
    margin-top: 22px;
}

/* Buttons */
.stButton > button {
    background-color: #315B9A;
    color: white;
    border-radius: 9px;
    border: none;
}
.stButton > button:hover {
    background-color: #4778B8;
    color: white;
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

if page == "Dashboard":
    st.title("📊 Customer Retention Dashboard")
    st.write("View your customer retention overview.")

elif page == "Customer Data":
    st.title("👥 Customer Data")
    st.write("Explore your uploaded customer records.")

elif page == "Churn Analysis":
    st.title("📉 Churn Analysis")
    st.write("Analyse customer churn patterns.")

    st.sidebar.divider()
    st.sidebar.markdown("""
<div style="
    background-color: #315B9A;
    padding: 12px;
    border-radius: 9px;
    color: white;
    font-size: 13px;
    font-weight: 600;
    text-align: center;
">
    📁 Upload your customer CSV file to begin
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
                # -------- RETAINIQ PREMIUM LOADING ANIMATION --------

        loading_placeholder = st.empty()

        loading_placeholder.markdown("""
        <style>
        @keyframes retainiq-loading {
            0% { transform: translateX(-110%); }
            100% { transform: translateX(300%); }
        }

        .retainiq-loader {
            background: #315B9A;
            padding: 28px;
            border-radius: 14px;
            margin: 12px 0;
        }

        .retainiq-title {
            color: #FFFFFF;
            font-size: 25px;
            font-weight: 700;
            margin-bottom: 8px;
        }

        .retainiq-subtitle {
            color: #F9E7B0;
            font-size: 14px;
            margin-bottom: 22px;
        }

        .retainiq-track {
            background: #FFFFFF35;
            height: 12px;
            border-radius: 20px;
            overflow: hidden;
        }

        .retainiq-bar {
            width: 35%;
            height: 100%;
            background: linear-gradient(
                90deg, #D9A928, #FFE49A, #D9A928
            );
            border-radius: 20px;
            animation: retainiq-loading 1.5s ease-in-out infinite;
        }

        .retainiq-footer {
            color: #FFFFFF;
            font-size: 12px;
            margin-top: 16px;
        }
        </style>

        <div class="retainiq-loader">
            <div class="retainiq-title">✨ RetainIQ</div>
            <div class="retainiq-subtitle">
                Analysing Customer Data
            </div>
            <div class="retainiq-track">
                <div class="retainiq-bar"></div>
            </div>
            <div class="retainiq-footer">
                ◈ Reading customer records | Preparing insights...
            </div>
        </div>
        """, unsafe_allow_html=True)

                import time

        loading_start = time.time()

        df = pd.read_csv(file)

        elapsed = time.time() - loading_start

        if elapsed < 2.5:
            time.sleep(2.5 - elapsed)

        loading_placeholder.empty()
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
        churned_customers = int(churned.sum())
        retained_customers = len(df) - churned_customers
        # --------------- CUSTOMER SELECTION --------------
        st.markdown("### 🔮 Predict Customer Churn")
        
        customer_options = ["All Customers"] + df.index.tolist()
        customer_choice = st.selectbox(
            "Select a customer to assess",
            customer_options,
            format_func=lambda x: (
                "All Customers"
                if x == "All Customers"
                else f"Customer {x + 1}"
            )
        )

        if customer_choice == "All Customers":
            st.write("### Overall Customer Details")
            st.dataframe(df, use_container_width=True)

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Customers", f"{len(df):,}")
            col2.metric("Churned Customers", f"{churned_customers:,}")
            col3.metric("Churn Rate", f"{churn_rate:.1%}")
            col4.metric("Retention Rate", f"{retention_rate:.1%}")
                        # -------- RETAINIQ ANIMATED DASHBOARD --------
            st.markdown("### ✨ Customer Retention Overview")

            chart_data = pd.DataFrame({
                "Customer Status": ["Churned", "Retained"],
                "Customers": [churned_customers, retained_customers]
            })

            chart_col1, chart_col2 = st.columns(2)

            # -------- DONUT CHART --------
            with chart_col1:
                st.markdown("#### Customer Distribution")

                fig_donut = px.pie(
                    chart_data,
                    names="Customer Status",
                    values="Customers",
                    hole=0.58,
                    color="Customer Status",
                    color_discrete_map={
                        "Churned": "#D9A928",
                        "Retained": "#315B9A"
                    }
                )

                fig_donut.update_traces(
                    textinfo="label+percent",
                    textposition="inside",
                    marker=dict(
                        line=dict(color="#FFFAEB", width=3)
                    )
                )

                fig_donut.update_layout(
                    paper_bgcolor="#FFFAEB",
                    font=dict(color="#315B9A", size=13),
                    margin=dict(t=20, b=20, l=10, r=10),
                    showlegend=False
                )

                st.plotly_chart(
                    fig_donut,
                    use_container_width=True
                )

            # -------- ANIMATED BAR CHART --------
            with chart_col2:
                st.markdown("#### Animated Customer Comparison")

                animation_data = []

                for progress in [0, 25, 50, 75, 100]:
                    for _, row in chart_data.iterrows():
                        animation_data.append({
                            "Progress": f"{progress}%",
                            "Customer Status": row["Customer Status"],
                            "Customers": int(
                                row["Customers"] * progress / 100
                            )
                        })

                animation_df = pd.DataFrame(animation_data)

                fig_bar = px.bar(
                    animation_df,
                    x="Customer Status",
                    y="Customers",
                    color="Customer Status",
                    animation_frame="Progress",
                    animation_group="Customer Status",
                    range_y=[
                        0,
                        max(1, int(max(churned_customers,
                                       retained_customers) * 1.2))
                    ],
                    color_discrete_map={
                        "Churned": "#D9A928",
                        "Retained": "#315B9A"
                    },
                    text="Customers"
                )

                fig_bar.update_traces(
                    textposition="outside"
                )

                fig_bar.update_layout(
                    paper_bgcolor="#FFFAEB",
                    plot_bgcolor="#FFFAEB",
                    font=dict(color="#315B9A", size=13),
                    margin=dict(t=20, b=30, l=20, r=20),
                    showlegend=False,
                    xaxis_title="Customer Status",
                    yaxis_title="Number of Customers",
                    transition=dict(
                        duration=700,
                        easing="cubic-in-out"
                    ),
                    updatemenus=[
                        dict(
                            type="buttons",
                            showactive=False,
                            buttons=[
                                dict(
                                    label="▶ Play",
                                    method="animate",
                                    args=[
                                        None,
                                        {
                                            "frame": {
                                                "duration": 700,
                                                "redraw": True
                                            },
                                            "transition": {
                                                "duration": 500
                                            },
                                            "fromcurrent": True
                                        }
                                    ]
                                ),
                                dict(
                                    label="⏸ Pause",
                                    method="animate",
                                    args=[
                                        [None],
                                        {
                                            "frame": {
                                                "duration": 0,
                                                "redraw": False
                                            },
                                            "mode": "immediate"
                                        }
                                    ]
                                )
                            ]
                        )
                    ]
                )

                st.plotly_chart(
                    fig_bar,
                    use_container_width=True
                )                  
        else:
            selected_customer = df.loc[customer_choice]

            st.write("### Selected Customer Details")
            st.dataframe(
                selected_customer.to_frame(),
                use_container_width=True
            )
        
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
