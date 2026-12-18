import sqlite3
from app import config

with sqlite3.connect(config.HR_DB) as db:
    db.execute("CREATE TABLE IF NOT EXISTS leave (employee_id TEXT PRIMARY KEY, balance INTEGER)")
    db.executemany("INSERT OR REPLACE INTO leave VALUES (?, ?)", [("E001", 12), ("E002", 7)])
print("Sample HR data created")
