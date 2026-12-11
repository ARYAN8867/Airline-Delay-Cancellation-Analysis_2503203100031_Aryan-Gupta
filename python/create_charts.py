import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "dataset" / "airline_flights_clean.csv"
OUTPUT = ROOT / "analytics" / "charts"

OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
sns.set_theme(style="whitegrid")

# 1. Countplot - Flights by Airline
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="airline", hue="airline", legend=False)
plt.title("Flight Count by Airline")
plt.xlabel("Airline")
plt.ylabel("Number of Flights")
plt.tight_layout()
plt.savefig(OUTPUT / "01_flights_by_airline.png", dpi=150)
plt.close()

# 2. Pie Chart - Cancellation Status
plt.figure(figsize=(7, 7))
df["cancelled"].value_counts().sort_index().plot(
    kind="pie",
    autopct="%1.1f%%",
    labels=["Not Cancelled", "Cancelled"],
    startangle=90
)
plt.title("Flight Cancellation Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(OUTPUT / "02_cancellation_pie.png", dpi=150)
plt.close()

# 3. Bar Chart - Average Arrival Delay by Airline
plt.figure(figsize=(9, 5))
avg_delay = df.groupby("airline")["arrival_delay"].mean().sort_values(ascending=False)
sns.barplot(x=avg_delay.index, y=avg_delay.values)
plt.title("Average Arrival Delay by Airline")
plt.xlabel("Airline")
plt.ylabel("Average Arrival Delay (minutes)")
plt.tight_layout()
plt.savefig(OUTPUT / "03_average_delay_airline.png", dpi=150)
plt.close()

# 4. Heatmap - Airline vs Origin Airport
plt.figure(figsize=(10, 6))
heatmap_data = df.pivot_table(
    index="airline",
    columns="origin_airport",
    values="arrival_delay",
    aggfunc="mean"
)
sns.heatmap(heatmap_data, annot=True, fmt=".1f", cmap="YlOrRd")
plt.title("Average Arrival Delay: Airline vs Origin Airport")
plt.tight_layout()
plt.savefig(OUTPUT / "04_delay_heatmap.png", dpi=150)
plt.close()

# 5. Scatter Plot - Departure vs Arrival Delay
plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=df,
    x="departure_delay",
    y="arrival_delay",
    alpha=0.6
)
plt.title("Departure Delay vs Arrival Delay")
plt.xlabel("Departure Delay (minutes)")
plt.ylabel("Arrival Delay (minutes)")
plt.tight_layout()
plt.savefig(OUTPUT / "05_delay_scatter.png", dpi=150)
plt.close()

# 6. Line Chart - Daily Average Arrival Delay
df["flight_date"] = pd.to_datetime(df["flight_date"])
daily_delay = df.groupby("flight_date")["arrival_delay"].mean()

plt.figure(figsize=(11, 5))
sns.lineplot(x=daily_delay.index, y=daily_delay.values, marker="o")
plt.title("Daily Average Arrival Delay")
plt.xlabel("Flight Date")
plt.ylabel("Average Arrival Delay (minutes)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT / "06_daily_delay_line.png", dpi=150)
plt.close()

# 7. Countplot - Cancellation Reasons
cancelled_df = df[df["cancelled"] == 1]

plt.figure(figsize=(9, 5))
sns.countplot(data=cancelled_df, x="cancellation_reason",
              hue="cancellation_reason", legend=False)
plt.title("Flights by Cancellation Reason")
plt.xlabel("Cancellation Reason")
plt.ylabel("Number of Flights")
plt.tight_layout()
plt.savefig(OUTPUT / "07_cancellation_reasons.png", dpi=150)
plt.close()

# 8. Bar Chart - Top 10 Delayed Routes
route_delay = (
    df.groupby("route")["arrival_delay"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
sns.barplot(x=route_delay.values, y=route_delay.index)
plt.title("Top 10 Routes with Highest Average Arrival Delay")
plt.xlabel("Average Arrival Delay (minutes)")
plt.ylabel("Route")
plt.tight_layout()
plt.savefig(OUTPUT / "08_top_delayed_routes.png", dpi=150)
plt.close()

print("SUCCESS! All 8 charts created.")
print("Charts saved in:", OUTPUT)
