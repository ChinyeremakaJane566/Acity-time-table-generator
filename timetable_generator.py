import sqlite3

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

TIME_SLOTS = [
    "8:30 - 10:30",
    "10:30 - 12:30",
    "12:30 - 2:00",   # before lunch
    "3:30 - 5:30"     # after lunch
]

def generate_timetable():
    conn = sqlite3.connect("timetable.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM timetable")

    cursor.execute("SELECT id, level, students FROM courses")
    courses = cursor.fetchall()

    slot_index = 0

    for course_id, level, students in courses:
        assigned = False
        attempts = 0

        while not assigned and attempts < 50:
            day = DAYS[slot_index % len(DAYS)]
            time_slot = TIME_SLOTS[slot_index % len(TIME_SLOTS)]

            # ❌ Wednesday free time after 2:30
            if day == "Wednesday" and time_slot == "3:30 - 5:30":
                slot_index += 1
                attempts += 1
                continue

            # ❌ Check for same-level clash
            cursor.execute("""
                SELECT 1
                FROM timetable t
                JOIN courses c ON t.course_id = c.id
                WHERE c.level = ?
                AND t.day = ?
                AND t.time_slot = ?
            """, (level, day, time_slot))

            clash = cursor.fetchone()
            if clash:
                slot_index += 1
                attempts += 1
                continue

            # ✅ Find suitable venue
            cursor.execute(
                "SELECT id FROM venues WHERE capacity >= ? ORDER BY capacity ASC LIMIT 1",
                (students,)
            )
            venue = cursor.fetchone()

            if venue:
                cursor.execute(
                    "INSERT INTO timetable (course_id, venue_id, day, time_slot) VALUES (?, ?, ?, ?)",
                    (course_id, venue[0], day, time_slot)
                )
                assigned = True
            else:
                print(f"⚠ No suitable venue for course with {students} students")
                assigned = True  # stop infinite loop

            slot_index += 1
            attempts += 1

        if not assigned:
            print(f"⚠ Could not schedule course ID {course_id}")

    conn.commit()
    conn.close()
    print("✔ Timetable generated with level-clash prevention")
