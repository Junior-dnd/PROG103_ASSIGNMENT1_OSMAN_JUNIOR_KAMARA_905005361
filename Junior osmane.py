# ---------- CONSTANTS ----------
TOTAL_DAYS = 20
PRESENT_MARK = "P"
ABSENT_MARK = "A"
LATE_MARK = "L"
MIN_ATTENDANCE = 75.0


# ---------- FUNCTIONS ----------

def display_menu():
    print("\n" + "=" * 50)
    print("         ATTENDANCE TRACKING SYSTEM")
    print("=" * 50)
    print("  1. Mark attendance for a student")
    print("  2. View all attendance records")
    print("  3. Search student attendance")
    print("  4. Exit")
    print("=" * 50)


def get_student_input():
    print("\n--- Enter Student Details ---")
    name = input("  Student Name : ").strip()
    student_id = input("  Student ID   : ").strip()

    attendance = []
    print(f"\n  Mark attendance for {TOTAL_DAYS} days.")
    print("  P = Present  |  A = Absent  |  L = Late")
    print("  " + "-" * 40)

    for day in range(1, TOTAL_DAYS + 1):
        while True:
            mark = input(f"  Day {day:>2}  : ").strip().upper()
            if mark in [PRESENT_MARK, ABSENT_MARK, LATE_MARK]:
                attendance.append(mark)
                break
            else:
                print("  [!] Invalid entry. Use P, A, or L only.")

    return {"name": name, "id": student_id, "attendance": attendance}


def calculate_attendance(attendance):
    present = attendance.count(PRESENT_MARK)
    absent = attendance.count(ABSENT_MARK)
    late = attendance.count(LATE_MARK)
    total_marked = len(attendance)

    # Late counts as half a day present
    effective_present = present + (late * 0.5)
    percentage = (effective_present / total_marked) * 100

    if percentage >= 90:
        status = "EXCELLENT"
    elif percentage >= MIN_ATTENDANCE:
        status = "SATISFACTORY"
    elif percentage >= 60:
        status = "WARNING"
    else:
        status = "CRITICAL - At risk of exclusion"

    return present, absent, late, percentage, status


def display_report(record):
    present, absent, late, percentage, status = calculate_attendance(record["attendance"])
    print("\n  ------- Attendance Report -------")
    print(f"  Name       : {record['name']}")
    print(f"  ID         : {record['id']}")
    print("  " + "-" * 33)

    # Display attendance row
    row = "  Days     : "
    for i, mark in enumerate(record["attendance"], start=1):
        row += f"{mark} "
        if i % 10 == 0:
            print(row)
            row = "             "
    if row.strip():
        print(row)

    print("  " + "-" * 33)
    print(f"  Present    : {present} day(s)")
    print(f"  Absent     : {absent} day(s)")
    print(f"  Late       : {late} day(s)")
    print(f"  Attendance : {percentage:.1f}%")
    print(f"  Status     : {status}")

    if percentage < MIN_ATTENDANCE:
        print(f"  [!] WARNING: Below minimum {MIN_ATTENDANCE}% attendance!")

    print("  " + "-" * 33)


def search_student(records):
    if not records:
        print("\n  [!] No records available to search.")
        return

    keyword = input("\n  Enter student name to search: ").strip().lower()
    found = []

    for record in records:
        if keyword in record["name"].lower():
            found.append(record)

    if found:
        print(f"\n  Found {len(found)} result(s):")
        for record in found:
            display_report(record)
    else:
        print("  [!] No student found with that name.")


def display_summary(records):
    if not records:
        print("\n  [!] No records found. Please add a student first.")
        return

    print("\n" + "=" * 50)
    print("           ALL ATTENDANCE RECORDS")
    print("=" * 50)

    total_percentage = 0.0
    excellent = 0
    satisfactory = 0
    warning = 0
    critical = 0
    best_student = None
    best_pct = -1

    for i, record in enumerate(records, start=1):
        present, absent, late, percentage, status = calculate_attendance(record["attendance"])
        print(f"\n  #{i}  {record['name']} (ID: {record['id']})")
        print(f"       Present: {present}  Absent: {absent}  Late: {late}  |  {percentage:.1f}%  |  {status}")
        total_percentage += percentage

        if "EXCELLENT" in status:
            excellent += 1
        elif "SATISFACTORY" in status:
            satisfactory += 1
        elif "WARNING" in status:
            warning += 1
        else:
            critical += 1

        if percentage > best_pct:
            best_pct = percentage
            best_student = record["name"]

    class_avg = total_percentage / len(records)

    print("\n" + "-" * 50)
    print("              CLASS SUMMARY")
    print("-" * 50)
    print(f"  Total Students   : {len(records)}")
    print(f"  Excellent        : {excellent}")
    print(f"  Satisfactory     : {satisfactory}")
    print(f"  Warning          : {warning}")
    print(f"  Critical         : {critical}")
    print(f"  Class Avg Attend : {class_avg:.1f}%")
    print(f"  Best Attendance  : {best_student} ({best_pct:.1f}%)")

    if class_avg >= 90:
        print("  Overall          : OUTSTANDING CLASS ATTENDANCE")
    elif class_avg >= MIN_ATTENDANCE:
        print("  Overall          : CLASS ATTENDANCE IS ACCEPTABLE")
    else:
        print("  Overall          : CLASS ATTENDANCE NEEDS ATTENTION")

    print("=" * 50)


def main():
    records = []
    running = True

    print("\n  Welcome to the Attendance Tracking System!")
    print(f"  Total Days: {TOTAL_DAYS}  |  Min Attendance: {MIN_ATTENDANCE}%")
    print("  P = Present  |  A = Absent  |  L = Late")

    while running:
        display_menu()
        choice = input("  Enter your choice (1/2/3/4): ").strip()

        if choice == "1":
            student = get_student_input()
            records.append(student)
            display_report(student)
            print("\n  [✓] Attendance record saved successfully!")

        elif choice == "2":
            display_summary(records)

        elif choice == "3":
            search_student(records)

        elif choice == "4":
            print("\n  Thank you for using the Attendance Tracker. Goodbye!\n")
            running = False

        else:
            print("  [!] Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()