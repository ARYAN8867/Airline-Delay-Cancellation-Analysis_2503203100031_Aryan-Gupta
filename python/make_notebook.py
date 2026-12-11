import nbformat as nbf
from pathlib import Path

nb = nbf.v4.new_notebook()

nb.cells = [
nbf.v4.new_markdown_cell("""# Airline Delay & Cancellation Analysis
## B.Tech Data Analytics Project

Analysis of airline delays, cancellations and flight performance using Python, Pandas, Matplotlib and Seaborn.
"""),

nbf.v4.new_code_cell("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)

print("Libraries imported successfully")
"""),

nbf.v4.new_code_cell("""# Load dataset
df = pd.read_csv("dataset/airline_flights_clean.csv")

if "flight_date" in df.columns:
    df["flight_date"] = pd.to_datetime(df["flight_date"], errors="coerce")

for col in ["departure_delay", "arrival_delay", "cancelled"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df.head()
"""),

nbf.v4.new_markdown_cell("## 1. Dataset Overview"),

nbf.v4.new_code_cell("""print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Duplicate Rows:", df.duplicated().sum())
display(df.describe(include="all").T)
display(df.isnull().sum().to_frame("Missing Values"))
"""),

nbf.v4.new_markdown_cell("## 2. Key Performance Indicators"),

nbf.v4.new_code_cell("""total_flights = len(df)
cancelled = df["cancelled"].fillna(0).sum()
completed = total_flights - cancelled

print("Total Flights:", total_flights)
print("Completed Flights:", int(completed))
print("Cancelled Flights:", int(cancelled))
print("Cancellation Rate:", round(cancelled / total_flights * 100, 2), "%")
print("Average Departure Delay:", round(df["departure_delay"].mean(), 2), "minutes")
print("Average Arrival Delay:", round(df["arrival_delay"].mean(), 2), "minutes")
"""),

nbf.v4.new_markdown_cell("""## 3. Airline Analysis

Average delays, flight counts and cancellation statistics by airline.
"""),

nbf.v4.new_code_cell("""airline_analysis = df.groupby("airline").agg(
    total_flights=("airline", "count"),
    avg_departure_delay=("departure_delay", "mean"),
    avg_arrival_delay=("arrival_delay", "mean"),
    cancelled_flights=("cancelled", "sum")
).round(2)

display(airline_analysis)
"""),

nbf.v4.new_markdown_cell("""# 4. Data Visualizations

## Chart 1: Correlation Heatmap
"""),

nbf.v4.new_code_cell("""sns.heatmap(df.select_dtypes(include="number").corr(),
            annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Flight Data Correlation Heatmap")
plt.tight_layout()
plt.show()
"""),

nbf.v4.new_markdown_cell("## Chart 2: Countplot - Flights by Airline"),

nbf.v4.new_code_cell("""sns.countplot(data=df, x="airline",
              order=df["airline"].value_counts().index)
plt.title("Number of Flights by Airline")
plt.xticks(rotation=30)
plt.show()
"""),

nbf.v4.new_markdown_cell("## Chart 3: Pie Chart - Cancellation Distribution"),

nbf.v4.new_code_cell("""df["cancelled"].fillna(0).map(
    {0: "Not Cancelled", 1: "Cancelled"}
).value_counts().plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Flight Cancellation Distribution")
plt.ylabel("")
plt.show()
"""),

nbf.v4.new_markdown_cell("## Chart 4: Bar Chart - Average Departure Delay"),

nbf.v4.new_code_cell("""df.groupby("airline")["departure_delay"].mean().sort_values(
    ascending=False
).plot(kind="bar")
plt.title("Average Departure Delay by Airline")
plt.ylabel("Delay in Minutes")
plt.show()
"""),

nbf.v4.new_markdown_cell("## Chart 5: Scatter Plot - Departure vs Arrival Delay"),

nbf.v4.new_code_cell("""sns.scatterplot(data=df, x="departure_delay",
                y="arrival_delay", hue="airline")
plt.title("Departure Delay vs Arrival Delay")
plt.show()
"""),

nbf.v4.new_markdown_cell("## Chart 6: Line Chart - Flight Delays Over Time"),

nbf.v4.new_code_cell("""daily = df.dropna(subset=["flight_date"]).groupby(
    "flight_date"
)["arrival_delay"].mean()

daily.plot(kind="line", marker="o")
plt.title("Average Arrival Delay Over Time")
plt.ylabel("Delay in Minutes")
plt.show()
"""),

nbf.v4.new_markdown_cell("## Chart 7: Bar Chart - Cancellations by Airline"),

nbf.v4.new_code_cell("""df.groupby("airline")["cancelled"].sum().sort_values(
    ascending=False
).plot(kind="bar")
plt.title("Cancelled Flights by Airline")
plt.ylabel("Cancelled Flights")
plt.show()
"""),

nbf.v4.new_markdown_cell("## Chart 8: Bar Chart - Cancellation Reasons"),

nbf.v4.new_code_cell("""reasons = df.loc[
    df["cancelled"] == 1, "cancellation_reason"
].dropna()

reasons = reasons[reasons.astype(str).str.strip() != ""]

if not reasons.empty:
    reasons.value_counts().plot(kind="bar")
    plt.title("Cancellation Reasons")
    plt.ylabel("Number of Flights")
    plt.show()
else:
    print("No cancellation reason data available.")
"""),

nbf.v4.new_markdown_cell("""# 5. Final Findings

Use the calculated results and charts to identify:

1. Airline with the highest average delay.
2. Airline with the most cancellations.
3. Relationship between departure and arrival delays.
4. Most common cancellation reason.
5. Overall flight cancellation rate.

**Conclusion:** This analysis helps understand airline operational performance and flight delay patterns.
""")
]

nb.metadata = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    },
    "language_info": {"name": "python"}
}

output = Path("Airline_Delay_Cancellation_Analysis.ipynb")
nbf.write(nb, output)

print("Notebook created successfully:", output.resolve())
print("Total cells:", len(nb.cells))
