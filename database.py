import sqlite3
from datetime import datetime

DB_NAME = "incidents.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            alert_type TEXT,
            location TEXT
        )
    """)

    conn.commit()
    conn.close()

def log_incident(alert_type, location):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO incidents (time, alert_type, location)
        VALUES (?, ?, ?)
    """, (time, alert_type, location))

    conn.commit()
    conn.close()
