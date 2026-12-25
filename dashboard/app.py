from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl Analytics")

st.subheader(
    "Late-night delivery: Growth, profitability and customer behaviour"
)

# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

@st.cache_data
def load_data():
    base_dir = Path(__file__).resolve().parent.parent

    data_path = base_dir / "cleaned_data" / "cleaned_orders.csv"

    data = pd.read_csv(data_path)

    data.columns = data.columns.str.strip().str.lower()

    data["created_at_ist"] = pd.to_datetime(
        data["created_at_ist"],
        errors="coerce"
    )

    return data


df = load_data()

# --------------------------------------------------
# DATA VALIDATION
# --------------------------------------------------

required_columns = [
    "order_id",
    "customer_id",
    "source_system",
    "status",
    "gmv",
    "created_at_ist",
    "delivered_minutes",
    "promised_minutes"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

cities = ["All"] + sorted(
    df["city"].dropna().unique().tolist()
)

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

sources = ["All"] + sorted(
    df["source_system"].dropna().unique().tolist()
)

selected_source = st.sidebar.selectbox(
    "Select Order Source",
    sources
)

filtered_df = df.copy()

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df["city"] == selected_city
    ]

if selected_source != "All":
    filtered_df = filtered_df[
        filtered_df["source_system"] == selected_source
    ]

# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_orders = filtered_df["order_id"].nunique()

delivered = filtered_df[
    filtered_df["status"].str.upper() == "DELIVERED"
]

q1 = delivered["order_id"].nunique()

hours = filtered_df["created_at_ist"].dt.hour

night_orders = filtered_df[
    (hours >= 22) | (hours < 6)
].copy()

night_order_count = night_orders["order_id"].nunique()

q3 = (
    night_order_count / total_orders * 100
    if total_orders > 0 else 0
)

night_customer_orders = (
    night_orders.groupby("customer_id")["order_id"]
    .nunique()
)

repeat_customers = (
    night_customer_orders > 1
).sum()

total_night_customers = night_customer_orders.count()

q8 = (
    repeat_customers / total_night_customers * 100
    if total_night_customers > 0 else 0
)

lift = None

# --------------------------------------------------
# KPI DISPLAY
# --------------------------------------------------

st.divider()

st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Delivered Orders",
        f"{q1:,}"
    )

with col2:
    st.metric(
        "Night Order Share",
        f"{q3:.2f}%"
    )

with col3:
    st.metric(
        "Night Repeat Rate",
        f"{q8:.2f}%"
    )

with col4:
    st.metric(
        "Experiment Lift",
        "Not available"
    )

# --------------------------------------------------
# ORDER STATUS DISTRIBUTION
# --------------------------------------------------

st.divider()

st.subheader("Order Status Distribution")

status_counts = (
    filtered_df["status"]
    .value_counts()
    .reset_index()
)

status_counts.columns = [
    "Status",
    "Orders"
]

fig1 = px.pie(
    status_counts,
    names="Status",
    values="Orders",
    title="Order Status Distribution",
    hole=0.4
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# --------------------------------------------------
# NIGHT ORDERS BY HOUR
# --------------------------------------------------

st.subheader("Night Orders by Hour")

night_orders["hour"] = (
    night_orders["created_at_ist"].dt.hour
)

hourly_orders = (
    night_orders.groupby("hour")["order_id"]
    .nunique()
    .reset_index(name="orders")
)

fig2 = px.bar(
    hourly_orders,
    x="hour",
    y="orders",
    title="Night Orders by Hour",
    labels={
        "hour": "Hour of Day",
        "orders": "Number of Orders"
    }
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# --------------------------------------------------
# CUSTOMER REPEAT BEHAVIOUR
# --------------------------------------------------

st.divider()

st.subheader("Customer Repeat Behaviour")

customer_orders = (
    filtered_df.groupby("customer_id")["order_id"]
    .nunique()
    .reset_index(name="total_orders")
)

fig3 = px.histogram(
    customer_orders,
    x="total_orders",
    title="Orders per Customer",
    labels={
        "total_orders": "Number of Orders",
        "count": "Number of Customers"
    }
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# --------------------------------------------------
# APP VS LEGACY POS COMPARISON
# --------------------------------------------------

st.divider()

st.subheader("App vs Legacy POS Comparison")

source_summary = (
    filtered_df.groupby("source_system")
    .agg(
        total_orders=("order_id", "nunique"),
        average_gmv=("gmv", "mean")
    )
    .reset_index()
)

col5, col6 = st.columns(2)

with col5:
    fig4 = px.bar(
        source_summary,
        x="source_system",
        y="total_orders",
        title="Order Volume by Source",
        labels={
            "source_system": "Order Source",
            "total_orders": "Total Orders"
        }
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

with col6:
    fig5 = px.bar(
        source_summary,
        x="source_system",
        y="average_gmv",
        title="Average GMV by Source",
        labels={
            "source_system": "Order Source",
            "average_gmv": "Average GMV"
        }
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

# --------------------------------------------------
# DELIVERY PERFORMANCE
# --------------------------------------------------

st.divider()

st.subheader("Delivery Performance")

delivery_data = filtered_df[
    filtered_df["status"].str.upper() == "DELIVERED"
].copy()

delivery_data = delivery_data.dropna(
    subset=["delivered_minutes", "promised_minutes"]
)

delivery_data["delivery_performance"] = (
    delivery_data["delivered_minutes"]
    <= delivery_data["promised_minutes"]
)

on_time_rate = (
    delivery_data["delivery_performance"].mean() * 100
    if len(delivery_data) > 0 else 0
)

col7, col8 = st.columns(2)

with col7:
    st.metric(
        "On-Time Delivery Rate",
        f"{on_time_rate:.2f}%"
    )

with col8:
    average_delivery = (
        delivery_data["delivered_minutes"].mean()
        if len(delivery_data) > 0 else 0
    )

    st.metric(
        "Average Delivery Time",
        f"{average_delivery:.2f} min"
    )

fig6 = px.histogram(
    delivery_data,
    x="delivered_minutes",
    title="Distribution of Delivery Time",
    labels={
        "delivered_minutes": "Delivery Time (Minutes)",
        "count": "Number of Orders"
    }
)

st.plotly_chart(
    fig6,
    use_container_width=True
)

# --------------------------------------------------
# REVENUE ANALYSIS
# --------------------------------------------------

st.divider()

st.subheader("Revenue Analysis")

revenue_summary = (
    filtered_df.groupby("source_system")["gmv"]
    .sum()
    .reset_index()
)

fig7 = px.bar(
    revenue_summary,
    x="source_system",
    y="gmv",
    title="Total GMV by Order Source",
    labels={
        "source_system": "Order Source",
        "gmv": "Total GMV"
    }
)

st.plotly_chart(
    fig7,
    use_container_width=True
)

st.caption(
    "Note: GMV represents gross merchandise value, "
    "not net profit. Experiment Lift is unavailable "
    "because the dataset contains no test group."
)
# NIGHT CONTRIBUTION PROXY BY CITY

hours = filtered_df["created_at_ist"].dt.hour

night_city_data = filtered_df[
    (hours >= 22) | (hours < 6)
].copy()

night_city_data["contribution_proxy"] = (
    night_city_data["gmv"]
    - night_city_data["discount"]
    + night_city_data["delivery_fee"]
)

night_city = (
    night_city_data.groupby("city")
    .agg(
        Contribution_Per_Order=(
            "contribution_proxy", "mean"
        )
    )
    .reset_index()
)
st.divider()

st.subheader("Night Contribution Proxy by City")

fig = px.bar(
    night_city,
    x="city",
    y="Contribution_Per_Order",
    color="Contribution_Per_Order",
    title="Average Night Contribution Proxy by City",
    labels={
        "city": "City",
        "Contribution_Per_Order": "Proxy per Order (₹)"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)
# --------------------------------------------------
# DELIVERED ORDERS AND ORDER PERIOD
# --------------------------------------------------

delivered_data = filtered_df[
    filtered_df["status"].str.upper() == "DELIVERED"
].copy()

hours = delivered_data["created_at_ist"].dt.hour

delivered_data["order_period"] = "Day"

delivered_data.loc[
    (hours >= 22) | (hours < 6),
    "order_period"
] = "Night"

# --------------------------------------------------
# CITY AND PERIOD FILTERS
# --------------------------------------------------

city_options = sorted(
    delivered_data["city"].dropna().unique()
)

city_filter = st.sidebar.multiselect(
    "Select City",
    city_options,
    default=city_options
)

period_options = ["Night", "Day"]

period_filter = st.sidebar.multiselect(
    "Select Period",
    period_options,
    default=period_options
)

filtered_data = delivered_data[
    (delivered_data["city"].isin(city_filter))
    &
    (delivered_data["order_period"].isin(period_filter))
]

st.subheader("Filtered Order Data")

st.dataframe(
    filtered_data,
    use_container_width=True
)

