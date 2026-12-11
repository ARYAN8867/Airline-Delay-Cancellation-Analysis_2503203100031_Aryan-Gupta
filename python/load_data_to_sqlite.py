
import sqlite3
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
csv_file = ROOT / "dataset" / "airline_flights_clean.csv"
db_file = ROOT / "database" / "airline.db"

if not csv_file.exists():
    raise FileNotFoundError(f"Clean CSV not found: {csv_file}")

df = pd.read_csv(csv_file)

conn = sqlite3.connect(db_file)

df.to_sql("flights", conn, if_exists="replace", index=False)

total = conn.execute("SELECT COUNT(*) FROM flights").fetchone()[0]

print("SQLite database created successfully!")
print("Records imported:", total)
print("Database:", db_file)

conn.close()
