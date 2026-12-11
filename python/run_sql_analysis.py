import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
db = ROOT / "database" / "airline.db"
sql_file = ROOT / "sql" / "01_basic_analysis.sql"

conn = sqlite3.connect(db)

queries = sql_file.read_text(encoding="utf-8").split(";")

for i, query in enumerate(queries, 1):
    if query.strip():
        print(f"\n--- QUERY {i} ---")
        cursor = conn.execute(query)
        print([col[0] for col in cursor.description])
        for row in cursor.fetchall():
            print(row)

conn.close()
