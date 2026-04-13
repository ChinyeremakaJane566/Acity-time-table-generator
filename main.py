from admin import (
    add_course,
    add_venue,
    view_courses,
    view_venues,
    generate,
    view_timetable
)

def main_menu():

    while True:
        print("\n=== UNIVERSITY TIMETABLE SYSTEM ===")
        print("1. Add Course")
        print("2. Add Venue")
        print("3. View Courses")
        print("4. View Venues")
        print("5. Generate Timetable")
        print("6. View Timetable")
        print("0. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_course()
        elif choice == "2":
            add_venue()
        elif choice == "3":
            view_courses()
        elif choice == "4":
            view_venues()
        elif choice == "5":
            generate()
        elif choice == "6":
            view_timetable()
        elif choice == "0":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu()
