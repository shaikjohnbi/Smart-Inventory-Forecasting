
import os
import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Smart Retail Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 Smart Retail Demand Forecasting")
st.subheader(
    "Sales Analytics | Machine Learning | Inventory Intelligence"
)

st.markdown("---")

# ==================================================
# 2. FILE PATHS
# ==================================================

FORECAST_PATH = "reports/forecast_predictions.csv"
METRICS_PATH = "reports/model_metrics.csv"
INVENTORY_PATH = "reports/inventory_recommendations.csv"

# ==================================================
# 3. CHECK REQUIRED FILES
# ==================================================

required_files = [
    FORECAST_PATH,
    METRICS_PATH,
    INVENTORY_PATH
]

missing_files = [
    file for file in required_files
    if not os.path.exists(file)
]

if missing_files:
    st.error("Required project files are missing.")

    for file in missing_files:
        st.write(f"- {file}")

    st.info(
        "Run the forecasting and inventory scripts "
        "from the project root directory."
    )

    st.stop()

# ==================================================
# 4. LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    forecast = pd.read_csv(
        FORECAST_PATH,
        parse_dates=["date"]
    )

    metrics = pd.read_csv(
        METRICS_PATH
    )

    inventory = pd.read_csv(
        INVENTORY_PATH
    )

    return forecast, metrics, inventory


forecast, metrics, inventory = load_data()

# ==================================================
# 5. SIDEBAR FILTERS
# ==================================================

st.sidebar.title("🎛️ Dashboard Filters")

st.sidebar.markdown("Select your analysis criteria.")

store_options = sorted(
    forecast["store_nbr"].dropna().unique().tolist()
)

family_options = sorted(
    forecast["family"].dropna().unique().tolist()
)

selected_store = st.sidebar.selectbox(
    "Select Store",
    ["All Stores"] + store_options
)

selected_family = st.sidebar.selectbox(
    "Select Product Family",
    ["All Families"] + family_options
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Use these filters to explore sales forecasts "
    "and inventory recommendations."
)

# ==================================================
# 6. APPLY FILTERS
# ==================================================

filtered_forecast = forecast.copy()
filtered_inventory = inventory.copy()

if selected_store != "All Stores":

    filtered_forecast = filtered_forecast[
        filtered_forecast["store_nbr"] == selected_store
    ]

    filtered_inventory = filtered_inventory[
        filtered_inventory["store_nbr"] == selected_store
    ]

if selected_family != "All Families":

    filtered_forecast = filtered_forecast[
        filtered_forecast["family"] == selected_family
    ]

    filtered_inventory = filtered_inventory[
        filtered_inventory["family"] == selected_family
    ]

# ==================================================
# 7. HANDLE EMPTY FILTER RESULTS
# ==================================================

if filtered_forecast.empty:

    st.warning("No forecast records found for this selection.")

    st.stop()

# ==================================================
# 8. BUSINESS OVERVIEW
# ==================================================

st.header("📌 Business Overview")

total_actual_sales = filtered_forecast["sales"].sum()

total_predicted_sales = (
    filtered_forecast["predicted_sales"].sum()
)

average_actual_sales = filtered_forecast["sales"].mean()

total_combinations = len(filtered_inventory)

high_priority = (
    filtered_inventory["inventory_priority"] == "High"
).sum()

medium_priority = (
    filtered_inventory["inventory_priority"] == "Medium"
).sum()

normal_priority = (
    filtered_inventory["inventory_priority"] == "Normal"
).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Actual Sales",
    f"{total_actual_sales:,.0f}"
)

col2.metric(
    "Predicted Sales",
    f"{total_predicted_sales:,.0f}"
)

col3.metric(
    "Average Sales",
    f"{average_actual_sales:,.2f}"
)

col4.metric(
    "Inventory Combinations",
    f"{total_combinations:,}"
)

st.markdown("---")

# ==================================================
# 9. SALES ANALYSIS
# ==================================================

st.header("📈 Sales Analysis")

daily_sales = (
    filtered_forecast.groupby("date")
    .agg(
        actual_sales=("sales", "sum"),
        predicted_sales=("predicted_sales", "sum")
    )
    .reset_index()
)

fig_sales = px.line(
    daily_sales,
    x="date",
    y=["actual_sales", "predicted_sales"],
    title="Daily Actual vs Predicted Sales",
    labels={
        "value": "Sales",
        "date": "Date",
        "variable": "Sales Type"
    }
)

fig_sales.update_layout(
    hovermode="x unified",
    legend_title="Sales Type"
)

st.plotly_chart(
    fig_sales,
    use_container_width=True
)

# ==================================================
# 10. PRODUCT FAMILY ANALYSIS
# ==================================================

st.subheader("🛒 Product Family Performance")

family_sales = (
    filtered_forecast.groupby("family")
    .agg(
        actual_sales=("sales", "sum"),
        predicted_sales=("predicted_sales", "sum")
    )
    .reset_index()
    .sort_values(
        "actual_sales",
        ascending=False
    )
    .head(10)
)

fig_family = px.bar(
    family_sales,
    x="family",
    y=["actual_sales", "predicted_sales"],
    barmode="group",
    title="Top 10 Product Families",
    labels={
        "value": "Sales",
        "family": "Product Family",
        "variable": "Sales Type"
    }
)

fig_family.update_layout(
    xaxis_tickangle=-35
)

st.plotly_chart(
    fig_family,
    use_container_width=True
)

# ==================================================
# 11. STORE PERFORMANCE
# ==================================================

st.subheader("🏬 Store Performance")

store_sales = (
    filtered_forecast.groupby("store_nbr")
    .agg(
        actual_sales=("sales", "sum"),
        predicted_sales=("predicted_sales", "sum")
    )
    .reset_index()
    .sort_values(
        "actual_sales",
        ascending=False
    )
    .head(10)
)

fig_store = px.bar(
    store_sales,
    x="store_nbr",
    y=["actual_sales", "predicted_sales"],
    barmode="group",
    title="Top 10 Stores by Sales",
    labels={
        "value": "Sales",
        "store_nbr": "Store Number",
        "variable": "Sales Type"
    }
)

st.plotly_chart(
    fig_store,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# 12. MACHINE LEARNING PERFORMANCE
# ==================================================

st.header("🤖 Machine Learning Performance")

st.markdown("### Model Evaluation Metrics")

st.dataframe(
    metrics.round(3),
    use_container_width=True,
    hide_index=True
)

# MAE and RMSE comparison

st.subheader("Model Error Comparison")

fig_errors = px.bar(
    metrics,
    x="Model",
    y=["MAE", "RMSE"],
    barmode="group",
    title="MAE and RMSE Comparison",
    labels={
        "value": "Error",
        "variable": "Metric"
    }
)

st.plotly_chart(
    fig_errors,
    use_container_width=True
)

# WAPE comparison separately

st.subheader("Weighted Absolute Percentage Error")

fig_wape = px.bar(
    metrics,
    x="Model",
    y="WAPE",
    title="WAPE Comparison",
    labels={
        "WAPE": "WAPE (%)",
        "Model": "Model"
    }
)

st.plotly_chart(
    fig_wape,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# 13. INVENTORY INTELLIGENCE
# ==================================================

st.header("📦 Inventory Intelligence")

inv_col1, inv_col2, inv_col3 = st.columns(3)

inv_col1.metric(
    "🔴 High Priority",
    f"{high_priority:,}"
)

inv_col2.metric(
    "🟠 Medium Priority",
    f"{medium_priority:,}"
)

inv_col3.metric(
    "🟢 Normal Priority",
    f"{normal_priority:,}"
)

# ==================================================
# 14. INVENTORY PRIORITY CHART
# ==================================================

st.subheader("Inventory Priority Distribution")

priority_counts = (
    filtered_inventory["inventory_priority"]
    .value_counts()
    .rename_axis("Priority")
    .reset_index(name="Combinations")
)

if not priority_counts.empty:

    fig_priority = px.pie(
        priority_counts,
        names="Priority",
        values="Combinations",
        title="Inventory Priority Distribution",
        hole=0.45
    )

    st.plotly_chart(
        fig_priority,
        use_container_width=True
    )

# ==================================================
# 15. REORDER POINT ANALYSIS
# ==================================================

st.subheader("Reorder Point Analysis")

if not filtered_inventory.empty:

    reorder_data = (
        filtered_inventory.sort_values(
            "reorder_point",
            ascending=False
        )
        .head(20)
    )

    fig_reorder = px.bar(
        reorder_data,
        x="family",
        y="reorder_point",
        color="inventory_priority",
        hover_data=[
            "store_nbr",
            "average_daily_demand",
            "safety_stock",
            "demand_std"
        ],
        title="Top 20 Store-Product Reorder Points",
        labels={
            "reorder_point": "Reorder Point",
            "family": "Product Family"
        }
    )

    fig_reorder.update_layout(
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        fig_reorder,
        use_container_width=True
    )

else:

    st.info("No inventory recommendations for this selection.")

# ==================================================
# 16. INVENTORY RECOMMENDATIONS TABLE
# ==================================================

st.subheader("📋 Inventory Recommendations")

display_columns = [
    "store_nbr",
    "family",
    "average_daily_demand",
    "demand_std",
    "safety_stock",
    "reorder_point",
    "review_period_demand",
    "inventory_priority"
]

if not filtered_inventory.empty:

    inventory_display = (
        filtered_inventory[display_columns]
        .sort_values(
            "reorder_point",
            ascending=False
        )
    )

    st.dataframe(
        inventory_display,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No inventory records available.")

# ==================================================
# 17. FORECAST ERROR ANALYSIS
# ==================================================

st.header("📉 Forecast Error Analysis")

error_df = filtered_forecast.copy()

error_df["absolute_error"] = (
    error_df["sales"] - error_df["predicted_sales"]
).abs()

error_col1, error_col2, error_col3 = st.columns(3)

error_col1.metric(
    "Mean Absolute Error",
    f"{error_df['absolute_error'].mean():,.2f}"
)

error_col2.metric(
    "Maximum Error",
    f"{error_df['absolute_error'].max():,.2f}"
)

error_col3.metric(
    "Mean Prediction Error",
    f"{(
        error_df['sales'] - error_df['predicted_sales']
    ).mean():,.2f}"
)

fig_error = px.histogram(
    error_df,
    x="absolute_error",
    nbins=50,
    title="Absolute Forecast Error Distribution",
    labels={
        "absolute_error": "Absolute Error"
    }
)

st.plotly_chart(
    fig_error,
    use_container_width=True
)

# ==================================================
# 18. DOWNLOAD REPORTS
# ==================================================

st.header("📥 Download Reports")

download_col1, download_col2, download_col3 = st.columns(3)

with download_col1:

    st.download_button(
        label="Download Forecast CSV",
        data=filtered_forecast.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="forecast_predictions.csv",
        mime="text/csv"
    )

with download_col2:

    st.download_button(
        label="Download Inventory CSV",
        data=filtered_inventory.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="inventory_recommendations.csv",
        mime="text/csv"
    )

with download_col3:

    st.download_button(
        label="Download Metrics CSV",
        data=metrics.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="model_metrics.csv",
        mime="text/csv"
    )

# ==================================================
# 19. PROJECT INFORMATION
# ==================================================

st.markdown("---")

with st.expander("About This Project"):

    st.write(
        """
        Smart Retail Demand Forecasting & Inventory Intelligence

        Project technologies:
        - Python
        - Pandas and NumPy
        - Scikit-learn
        - SQL and SQLite
        - Streamlit
        - Plotly
        - Machine Learning

        Main capabilities:
        - Retail sales analysis
        - Demand forecasting
        - Model evaluation
        - Safety stock estimation
        - Reorder point calculation
        - Inventory priority analysis
        """
    )

    st.warning(
        "Inventory calculations use predicted sales as a demand proxy "
        "and illustrative lead-time assumptions. They do not use "
        "live warehouse stock or supplier data."
    )

# ==================================================
# 20. FOOTER
# ==================================================

st.markdown("---")

st.caption(
    "Smart Retail Demand Forecasting & Inventory Intelligence"
)

st.caption(
    "Built with Python | Pandas | Scikit-learn | SQL | Streamlit | Plotly"
)

st.success("Dashboard loaded successfully!")
