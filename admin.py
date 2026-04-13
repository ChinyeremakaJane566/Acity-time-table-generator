import sqlite3
from timetable_generator import generate_timetable

def add_course():
    code = input("Course code: ")
    lecturer = input("Lecturer name: ")

    try:
        level = int(input("Level (100/200/300/400): "))
        students = int(input("Number of students: "))
    except ValueError:
        print("✖ Level and students must be numbers")
        return

    conn = sqlite3.connect("timetable.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO courses (code, lecturer, level, students) VALUES (?, ?, ?, ?)",
            (code, lecturer, level, students)
        )
        conn.commit()
        print("✔ Course added")
    except sqlite3.IntegrityError:
        print("✖ Course already exists")

    conn.close()


def add_venue():
    name = input("Venue name: ")

    try:
        capacity = int(input("Capacity: "))
    except ValueError:
        print("✖ Capacity must be a number")
        return

    conn = sqlite3.connect("timetable.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO venues (name, capacity) VALUES (?, ?)",
            (name, capacity)
        )
        conn.commit()
        print("✔ Venue added")
    except sqlite3.IntegrityError:
        print("✖ Venue already exists")

    conn.close()


def view_courses():
    conn = sqlite3.connect("timetable.db")
    cursor = conn.cursor()
    cursor.execute("SELECT code, level, students FROM courses")
    for row in cursor.fetchall():
        print(row)
    conn.close()


def view_venues():
    conn = sqlite3.connect("timetable.db")
    cursor = conn.cursor()
    cursor.execute("SELECT name, capacity FROM venues")
    for row in cursor.fetchall():
        print(row)
    conn.close()


def generate():
    generate_timetable()


def view_timetable():
    conn = sqlite3.connect("timetable.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT c.code, t.day, t.time_slot, v.name
    FROM timetable t
    JOIN courses c ON t.course_id = c.id
    JOIN venues v ON t.venue_id = v.id
    ORDER BY t.day, t.time_slot
    """)

    rows = cursor.fetchall()

    if not rows:
        print("No timetable generated yet.")
    else:
        for row in rows:
            print(row)

    conn.close()
