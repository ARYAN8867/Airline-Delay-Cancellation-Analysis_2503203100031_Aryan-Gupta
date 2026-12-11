import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="Airline Analysis Dashboard",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ Airline Delay & Cancellation Analysis")
st.caption("Interactive Data Analytics Dashboard | SQLite + Python + Streamlit")

# ---------------------------------
# DATABASE CONNECTION
# ---------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "airline.db"


@st.cache_data
def load_data():
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)

    tables = pd.read_sql_query(
        "SELECT name FROM sqlite_master WHERE type='table'",
        conn
    )["name"].tolist()

    # Prefer the existing populated flights table.
    if "flights" in tables:
        df = pd.read_sql_query("SELECT * FROM flights", conn)

    elif "fact_flights" in tables:
        df = pd.read_sql_query("""
            SELECT
                f.*,
                a.airline_code AS airline,
                ao.airport_code AS origin_airport,
                ad.airport_code AS destination_airport,
                cr.reason_name AS cancellation_reason
            FROM fact_flights f
            LEFT JOIN airlines a ON f.airline_id = a.airline_id
            LEFT JOIN airports ao ON f.origin_airport_id = ao.airport_id
            LEFT JOIN airports ad ON f.destination_airport_id = ad.airport_id
            LEFT JOIN cancellation_reasons cr
                ON f.cancellation_reason_id = cr.reason_id
        """, conn)

    else:
        conn.close()
        raise ValueError("No flights or fact_flights table found.")

    conn.close()
    return df


try:
    df = load_data()
except Exception as e:
    st.error(f"Database loading error: {e}")
    st.stop()

if df.empty:
    st.warning("No flight records found in the database.")
    st.stop()

# ---------------------------------
# DATA PREPARATION
# ---------------------------------
required = ["airline", "departure_delay", "arrival_delay", "cancelled"]

missing = [col for col in required if col not in df.columns]

if missing:
    st.error(f"Missing required database columns: {missing}")
    st.stop()

for col in ["departure_delay", "arrival_delay", "cancelled"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["cancelled"] = df["cancelled"].fillna(0)

if "flight_date" in df.columns:
    df["flight_date"] = pd.to_datetime(
        df["flight_date"], errors="coerce"
    )

if "route" not in df.columns:
    if {"origin_airport", "destination_airport"}.issubset(df.columns):
        df["route"] = (
            df["origin_airport"].astype(str)
            + " → "
            + df["destination_airport"].astype(str)
        )
    else:
        df["route"] = "Unknown"

if "cancellation_reason" not in df.columns:
    df["cancellation_reason"] = "Unknown"

# ---------------------------------
# SIDEBAR FILTERS
st.sidebar.header("Dashboard Slicers")

filtered = df.copy()

# 1. Airline slicer
if "airline" in filtered.columns:
    options = sorted(filtered["airline"].dropna().astype(str).unique())
    selected = st.sidebar.multiselect(
        "Airline",
        options,
        default=options
    )
    filtered = filtered[filtered["airline"].astype(str).isin(selected)]

# 2. Origin airport slicer
if "origin_airport" in filtered.columns:
    options = sorted(filtered["origin_airport"].dropna().astype(str).unique())
    selected = st.sidebar.multiselect(
        "Origin Airport",
        options,
        default=options
    )
    filtered = filtered[filtered["origin_airport"].astype(str).isin(selected)]

# 3. Destination airport slicer
if "destination_airport" in filtered.columns:
    options = sorted(filtered["destination_airport"].dropna().astype(str).unique())
    selected = st.sidebar.multiselect(
        "Destination Airport",
        options,
        default=options
    )
    filtered = filtered[filtered["destination_airport"].astype(str).isin(selected)]

# 4. Route slicer
if "route" in filtered.columns:
    options = sorted(filtered["route"].dropna().astype(str).unique())
    selected = st.sidebar.multiselect(
        "Flight Route",
        options,
        default=options
    )
    filtered = filtered[filtered["route"].astype(str).isin(selected)]

# 5. Flight status slicer
status = st.sidebar.selectbox(
    "Flight Status",
    ["All Flights", "Completed", "Cancelled"]
)

if status == "Completed":
    filtered = filtered[filtered["cancelled"] == 0]
elif status == "Cancelled":
    filtered = filtered[filtered["cancelled"] == 1]

# 6. Cancellation reason slicer
if "cancellation_reason" in filtered.columns:
    reasons = filtered.loc[
        filtered["cancelled"] == 1,
        "cancellation_reason"
    ].dropna().astype(str).unique().tolist()

    if reasons:
        selected_reasons = st.sidebar.multiselect(
            "Cancellation Reason",
            sorted(reasons),
            default=sorted(reasons)
        )

        filtered = filtered[
            (filtered["cancelled"] == 0) |
            (filtered["cancellation_reason"].astype(str).isin(selected_reasons))
        ]

# 7. Date range slicer
if "flight_date" in filtered.columns and filtered["flight_date"].notna().any():
    min_date = filtered["flight_date"].min().date()
    max_date = filtered["flight_date"].max().date()

    date_range = st.sidebar.date_input(
        "Flight Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        filtered = filtered[
            filtered["flight_date"].dt.date.between(start_date, end_date)
        ]

if filtered.empty:
    st.warning("No flights match the selected slicers.")
    st.stop()

# KEY PERFORMANCE INDICATORS
# ---------------------------------
total = len(filtered)
cancelled = int(filtered["cancelled"].sum())
completed = total - cancelled

cancel_rate = cancelled / total * 100 if total else 0

avg_departure = filtered["departure_delay"].mean()
avg_arrival = filtered["arrival_delay"].mean()

st.subheader("Key Performance Indicators")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Flights", f"{total:,}")
c2.metric("Completed Flights", f"{completed:,}")
c3.metric("Cancelled Flights", f"{cancelled:,}")
c4.metric("Cancellation Rate", f"{cancel_rate:.2f}%")
c5.metric("Avg Departure Delay", f"{avg_departure:.2f} min" if pd.notna(avg_departure) else "N/A")

st.divider()

c1, c2 = st.columns(2)

c1.metric(
    "Average Arrival Delay",
    f"{avg_arrival:.2f} minutes" if pd.notna(avg_arrival) else "N/A"
)

c2.metric("Airlines Analysed", filtered["airline"].nunique())

st.divider()

# ---------------------------------
# AIRLINE ANALYSIS
# ---------------------------------
st.subheader("Airline Performance Analysis")

airline_stats = filtered.groupby("airline").agg(
    total_flights=("airline", "count"),
    avg_departure_delay=("departure_delay", "mean"),
    avg_arrival_delay=("arrival_delay", "mean"),
    cancelled_flights=("cancelled", "sum")
).reset_index()

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        airline_stats,
        x="airline",
        y="total_flights",
        color="airline",
        title="Flights by Airline",
        labels={"airline": "Airline", "total_flights": "Flights"}
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        airline_stats,
        x="airline",
        y="avg_departure_delay",
        color="airline",
        title="Average Departure Delay",
        labels={"avg_departure_delay": "Delay (minutes)"}
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Airline Statistics")
st.dataframe(airline_stats.round(2), use_container_width=True)

st.divider()

# ---------------------------------
# CANCELLATION ANALYSIS
# ---------------------------------
st.subheader("Flight Cancellation Analysis")

col1, col2 = st.columns(2)

with col1:
    status = pd.Series({
        "Completed": completed,
        "Cancelled": cancelled
    })

    fig = px.pie(
        names=status.index,
        values=status.values,
        title="Cancellation Distribution",
        hole=0.4
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    reasons = filtered.loc[
        filtered["cancelled"] == 1, "cancellation_reason"
    ].dropna()

    reasons = reasons[
        reasons.astype(str).str.strip().ne("")
        & reasons.astype(str).str.lower().ne("unknown")
    ]

    if not reasons.empty:
        reason_counts = reasons.value_counts().reset_index()
        reason_counts.columns = ["Reason", "Count"]

        fig = px.bar(
            reason_counts,
            x="Reason",
            y="Count",
            color="Reason",
            title="Cancellation Reasons"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Cancellation reason data is not available.")

st.divider()

# ---------------------------------
# DELAY ANALYSIS
# ---------------------------------
st.subheader("Flight Delay Analysis")

col1, col2 = st.columns(2)

with col1:
    fig = px.scatter(
        filtered,
        x="departure_delay",
        y="arrival_delay",
        color="airline",
        hover_data=["route"],
        title="Departure Delay vs Arrival Delay",
        labels={
            "departure_delay": "Departure Delay (minutes)",
            "arrival_delay": "Arrival Delay (minutes)"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    if "flight_date" in filtered.columns:
        daily = (
            filtered.dropna(subset=["flight_date"])
            .groupby("flight_date")["arrival_delay"]
            .mean()
            .reset_index()
        )

        if not daily.empty:
            fig = px.line(
                daily,
                x="flight_date",
                y="arrival_delay",
                markers=True,
                title="Average Arrival Delay Over Time"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No valid flight dates available.")
    else:
        st.info("Flight date column is unavailable.")

st.divider()

# ---------------------------------
# ROUTE ANALYSIS
# ---------------------------------
st.subheader("Top 5 Delayed Routes")

route_stats = (
    filtered.groupby("route")
    .agg(
        total_flights=("route", "count"),
        avg_delay=("arrival_delay", "mean")
    )
    .reset_index()
    .sort_values("avg_delay", ascending=False)
    .head(5)
)

if not route_stats.empty:
    fig = px.bar(
        route_stats,
        x="route",
        y="avg_delay",
        color="avg_delay",
        title="Top 5 Routes by Average Arrival Delay"
    )
    st.plotly_chart(fig, use_container_width=True)

st.dataframe(route_stats.round(2), use_container_width=True)

# ---------------------------------
# RAW DATA
# ---------------------------------
with st.expander("View Flight Dataset"):
    st.dataframe(filtered, use_container_width=True)

# ---------------------------------
# DOWNLOAD REPORT
# ---------------------------------
csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Flight Data",
    data=csv,
    file_name="airline_analysis.csv",
    mime="text/csv"
)

st.caption("Airline Delay & Cancellation Analysis | Data Analytics Project")
