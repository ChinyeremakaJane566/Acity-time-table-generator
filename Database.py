import sqlite3

def init_db():
    conn = sqlite3.connect("timetable.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT UNIQUE,
        lecturer TEXT,
        level INTEGER,
        students INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS venues (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        capacity INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS timetable (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_id INTEGER,
        venue_id INTEGER,
        day TEXT,
        time_slot TEXT
    )
    """)

    conn.commit()
    conn.close()
