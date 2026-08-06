import json

students = []
FILE_NAME = "student.json"


def load_data():
    global students
    try:
        with open(FILE_NAME, "r") as file:
            students = json.load(file)
    except:
        students = []


def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student():
    student = {}

    sid = input("Enter Student ID: ")

    # Check if ID already exists
    for s in students:
        if s["id"] == sid:
            print("Student ID already exists. Please use a unique ID.\n")
            return

    student["id"] = sid
    student["name"] = input("Enter Student Name: ")
    student["age"] = input("Enter Student Age: ")
    student["course"] = input("Enter Course: ")

    students.append(student)
    save_data()
    print("Student added successfully.\n")


def view_students():
    if len(students) == 0:
        print("No student records found.\n")
        return

    print("\nStudent Records")
    print("-" * 50)

    for student in students:
        print("ID     :", student["id"])
        print("Name   :", student["name"])
        print("Age    :", student["age"])
        print("Course :", student["course"])
        print("-" * 50)


def search_student():
    sid = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == sid:
            print("\nStudent Found")
            print("ID     :", student["id"])
            print("Name   :", student["name"])
            print("Age    :", student["age"])
            print("Course :", student["course"])
            return

    print("Student not found.\n")


def update_student():
    sid = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == sid:
            student["name"] = input("Enter New Name: ")
            student["age"] = input("Enter New Age: ")
            student["course"] = input("Enter New Course: ")

            save_data()
            print("Student updated successfully.\n")
            return

    print("Student not found.\n")


def delete_student():
    sid = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == sid:
            students.remove(student)
            save_data()
            print("Student deleted successfully.\n")
            return

    print("Student not found.\n")


# Remove duplicate IDs from existing JSON data
def remove_duplicate_students():
    global students

    unique_students = []
    seen_ids = set()

    for student in students:
        if student["id"] not in seen_ids:
            unique_students.append(student)
            seen_ids.add(student["id"])

    if len(unique_students) != len(students):
        students = unique_students
        save_data()


# Load existing data
load_data()

# Remove duplicate records (if any)
remove_duplicate_students()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")