import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="OLA Ride Analytics Dashboard",
    layout="wide"
)

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("OLA_DataSet_csv_file.csv")

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Hour"] = pd.to_datetime(df["Time"], errors="coerce").dt.hour

# -----------------------------
# TITLE
# -----------------------------
st.title("🚖 OLA Ride Analytics Dashboard")
st.markdown("Interactive dashboard analyzing ride demand, revenue, cancellations, and ratings.")

# -----------------------------
# SIDEBAR FILTERS (NO DEFAULT)
# -----------------------------
st.sidebar.header("Filters")

vehicle_filter = st.sidebar.multiselect(
    "Select Vehicle Type",
    options=df["Vehicle_Type"].dropna().unique()
)

payment_filter = st.sidebar.multiselect(
    "Select Payment Method",
    options=df["Payment_Method"].dropna().unique()
)

# Apply filters only if selected
filtered_df = df.copy()

if vehicle_filter:
    filtered_df = filtered_df[filtered_df["Vehicle_Type"].isin(vehicle_filter)]

if payment_filter:
    filtered_df = filtered_df[filtered_df["Payment_Method"].isin(payment_filter)]

# -----------------------------
# KPI SECTION
# -----------------------------
total_rides = filtered_df["Booking_ID"].count()
total_revenue = filtered_df["Booking_Value"].sum()
successful_rides = filtered_df[filtered_df["Booking_Status"] == "Success"].shape[0]

avg_customer_rating = filtered_df["Customer_Rating"].mean()
avg_driver_rating = filtered_df["Driver_Ratings"].mean()

st.subheader("Key Performance Indicators")

k1,k2,k3,k4,k5 = st.columns(5)

k1.metric("Total Rides", f"{total_rides:,}")
k2.metric("Successful Rides", f"{successful_rides:,}")
k3.metric("Total Revenue", f"₹{total_revenue:,.0f}")
k4.metric("Avg Customer Rating", round(avg_customer_rating,2))
k5.metric("Avg Driver Rating", round(avg_driver_rating,2))

st.divider()

# -----------------------------
# TABS
# -----------------------------
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "Overview",
    "Vehicle Analysis",
    "Revenue",
    "Peak Hours",
    "Top Customers",
    "Ratings",
    "SQL Queries"
])


with tab1:

    st.subheader("Ride Trends")

    col1, col2 = st.columns(2)

    with col1:
        ride_trend = filtered_df.groupby("Date")["Booking_ID"].count().reset_index()

        fig1 = px.line(
            ride_trend,
            x="Date",
            y="Booking_ID",
            title="Ride Volume Over Time"
        )

        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = px.pie(
            filtered_df,
            names="Booking_Status",
            hole=0.45,
            title="Booking Status Distribution"
        )

        st.plotly_chart(fig2, use_container_width=True)

with tab2:

    st.subheader("Vehicle Performance")

    vehicle_distance = filtered_df.groupby("Vehicle_Type")["Ride_Distance"].mean().reset_index()

    fig3 = px.bar(
        vehicle_distance,
        x="Vehicle_Type",
        y="Ride_Distance",
        title="Average Ride Distance"
    )

    st.plotly_chart(fig3, use_container_width=True)

with tab3:

    st.subheader("Revenue by Payment Method")

    payment_rev = filtered_df.groupby("Payment_Method")["Booking_Value"].sum().reset_index()

    fig4 = px.bar(
        payment_rev,
        x="Payment_Method",
        y="Booking_Value",
        title="Revenue by Payment Method"
    )

    st.plotly_chart(fig4, use_container_width=True)

with tab4:

    st.subheader("Peak Ride Demand")

    hour_data = filtered_df.groupby("Hour")["Booking_ID"].count().reset_index()

    fig5 = px.bar(
        hour_data,
        x="Hour",
        y="Booking_ID",
        title="Ride Demand by Hour"
    )

    st.plotly_chart(fig5, use_container_width=True)

with tab5:

    st.subheader("Top 5 Customers by Booking Value")

    top_customers = (
        filtered_df.groupby("Customer_ID")["Booking_Value"]
        .sum()
        .reset_index()
        .sort_values(by="Booking_Value", ascending=False)
        .head(5)
    )

    st.dataframe(top_customers, use_container_width=True)


with tab6:

    st.subheader("Ratings Analysis")

    col5, col6 = st.columns(2)

    with col5:
        rating_counts = filtered_df["Customer_Rating"].value_counts().reset_index()
        rating_counts.columns = ["Customer_Rating", "Count"]

        fig6 = px.bar(
            rating_counts,
            x="Customer_Rating",
            y="Count",
            title="Customer Rating Distribution",
            text="Count"
        )

        st.plotly_chart(fig6, use_container_width=True)

    with col6:
        rating_counts = filtered_df["Customer_Rating"].value_counts().reset_index()
        rating_counts.columns = ["Rating", "Count"]

        fig7 = px.pie(
            rating_counts,
            names="Rating",
            values="Count",
            hole=0.4,
            title="Customer Ratings Distribution"
        )

        st.plotly_chart(fig7, use_container_width=True)

    with tab7:

        st.subheader("SQL Queries Used in OLA Ride Analysis")

        st.markdown(
        "Below are the SQL queries used for data cleaning and analysis in the OLA Ride Analytics project."
        )

        # Read SQL file
        with open("index.SQL", "r") as file:
            sql_code = file.read()

        # Display SQL code
        st.code(sql_code, language="sql")
            


    














