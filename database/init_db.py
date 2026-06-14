# database/init_db.py

import sqlite3

conn = sqlite3.connect("database/smarttrip.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS trips(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    destination TEXT,
    budget REAL,
    days INTEGER,
    interests TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")