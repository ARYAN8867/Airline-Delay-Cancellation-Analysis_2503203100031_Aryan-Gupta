from pathlib import Path

file = Path("streamlit/app.py")
code = file.read_text(encoding="utf-8")

start = code.index("# SIDEBAR FILTERS")
end = code.index("# KEY PERFORMANCE INDICATORS")

new_filters = '''# SIDEBAR FILTERS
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

'''

code = code[:start] + new_filters + code[end:]
file.write_text(code, encoding="utf-8")

print("Dashboard slicers added successfully!")
print("Updated file:", file.resolve())
