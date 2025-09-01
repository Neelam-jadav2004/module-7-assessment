from datetime import datetime

# In-memory attendance data
attendance_data = {}

# --------- Core Functions ---------

def mark_attendance():
    name = input("Enter student name: ").strip()
    roll = input("Enter roll number: ").strip()
    course = input("Enter course name: ").strip()
    date = input("Enter date (YYYY-MM-DD): ").strip()

    # Validation
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return

    key = (roll, name, course)
    if key not in attendance_data:
        attendance_data[key] = set()
    
    if date in attendance_data[key]:
        print("Attendance already marked for this date.")
    else:
        attendance_data[key].add(date)
        print("Attendance marked successfully.")

def generate_report():
    print("\n1. Individual Student Report")
    print("2. Full Class Report")
    choice = input("Choose report type (1/2): ").strip()

    if choice == "1":
        roll = input("Enter student roll number: ").strip()
        found = False
        for (r, name, course), dates in attendance_data.items():
            if r == roll:
                found = True
                print(f"\nReport for {name} ({roll}) - {course}")
                print(f"Total Days Present: {len(dates)}")
                percentage = (len(dates) / total_working_days()) * 100
                print(f"Attendance %: {percentage:.2f}%")
                if percentage < 75:
                    print("⚠️ Defaulter")
        if not found:
            print("No data found for given roll number.")

    elif choice == "2":
        print("\nClass Attendance Report")
        print("-" * 40)
        print("{:<10} {:<15} {:<10} {:<8} {:<10}".format("Roll", "Name", "Course", "Days", "Status"))
        print("-" * 40)
        for (roll, name, course), dates in attendance_data.items():
            days_present = len(dates)
            percentage = (days_present / total_working_days()) * 100
            status = "Defaulter" if percentage < 75 else "OK"
            print("{:<10} {:<15} {:<10} {:<8} {:<10}".format(roll, name, course, days_present, status))
    else:
        print("Invalid choice.")

def total_working_days():
    # Assume total 30 working days for example
    return 30

def main_menu():
    while True:
        print("\n--- EduTrack Attendance System ---")
        print("1. Mark Attendance")
        print("2. Generate Report")
        print("3. Exit")
        option = input("Enter your choice: ").strip()

        if option == '1':
            mark_attendance()
        elif option == '2':
            generate_report()
        elif option == '3':
            print("Exiting EduTrack...")
            break
        else:
            print("Invalid choice. Try again.")

# --------- Run the program ---------
if __name__ == "__main__":
    main_menu()
