import sqlite3, sys, pathlib
DB = "bank_ecom.db"
if len(sys.argv) < 2:
    print("Usage: python run_sql.py <sql-file>")
    raise SystemExit(1)
sql_path = pathlib.Path(sys.argv[1])
if not sql_path.exists():
    print(f"SQL file not found: {sql_path}")
    raise SystemExit(1)
conn = sqlite3.connect(DB)
try:
    with open(sql_path, "r", encoding="utf-8") as f:
        script = f.read()
    conn.executescript(script)
    conn.commit()
    print(f"Executed {sql_path.name} on {DB}")
finally:
    conn.close()
