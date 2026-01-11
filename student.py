students = {}

def add_student():
    roll = input("Enter Roll Number: ")
    if roll in students:
        print("Student already exists.")
        return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    students[roll] = {
        "name": name,
        "age": age,
        "course": course
    }
    print("Student added successfully.")

def view_students():
    if not students:
        print("No students found.")
        return

    print("\n--- Student List ---")
    for roll, info in students.items():
        print(
            f"Roll: {roll} | Name: {info['name']} | "
            f"Age: {info['age']} | Course: {info['course']}"
        )

def search_student():
    roll = input("Enter Roll Number to search: ")
    student = students.get(roll)

    if student:
        print("\nStudent Found")
        print(f"Name  : {student['name']}")
        print(f"Age   : {student['age']}")
        print(f"Course: {student['course']}")
    else:
        print("Student not found.")

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    if roll in students:
        del students[roll]
        print("Student deleted.")
    else:
        print("Student not found.")

def main():
    while True:
        print("\n=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting Student Management System.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
