# database/db_operations.py

import sqlite3

DB_PATH = "database/smarttrip.db"


def save_trip(destination, budget, days, interests):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO trips
        (destination,budget,days,interests)
        VALUES(?,?,?,?)
    """, (
        destination,
        budget,
        days,
        interests
    ))

    conn.commit()
    conn.close()


def get_all_trips():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM trips
        ORDER BY id DESC
    """)

    trips = cursor.fetchall()

    conn.close()

    return trips