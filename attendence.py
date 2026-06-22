import sqlite3

# Connect Database
conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    attendance TEXT NOT NULL
)
""")
conn.commit()


def add_student():
    name = input("Enter Student Name: ")
    attendance = input("Present or Absent (P/A): ")

    cursor.execute(
        "INSERT INTO students(name, attendance) VALUES (?, ?)",
        (name, attendance)
    )
    conn.commit()
    print("Student Attendance Added Successfully!\n")


def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if len(records) == 0:
        print("No Records Found.\n")
    else:
        print("\nAttendance Records")
        print("-" * 30)
        for row in records:
            print(f"ID: {row[0]} | Name: {row[1]} | Attendance: {row[2]}")
        print()


def update_attendance():
    student_id = int(input("Enter Student ID: "))
    attendance = input("Enter New Attendance (P/A): ")

    cursor.execute(
        "UPDATE students SET attendance=? WHERE id=?",
        (attendance, student_id)
    )
    conn.commit()
    print("Attendance Updated Successfully!\n")


def delete_record():
    student_id = int(input("Enter Student ID to Delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )
    conn.commit()
    print("Record Deleted Successfully!\n")


while True:
    print("===== Student Attendance System =====")
    print("1. Add Attendance")
    print("2. View Attendance")
    print("3. Update Attendance")
    print("4. Delete Attendance")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_attendance()

    elif choice == "4":
        delete_record()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!\n")

conn.close()