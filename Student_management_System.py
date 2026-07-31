students = []

def add_student():
    print("\n----- Add Student -----")
    student = {
        "ID": input("Enter Student ID: "),
        "Name": input("Enter Student Name: "),
        "Age": input("Enter Age: "),
        "Department": input("Enter Department: "),
        "Marks": input("Enter Marks: ")
    }
    students.append(student)
    print("\nStudent added successfully!")

def view_students():
    print("\n----- Student Records -----")
    if not students:
        print("No student records found.")
    else:
        print("-" * 70)
        print(f"{'ID':<10}{'Name':<20}{'Age':<8}{'Department':<18}{'Marks':<10}")
        print("-" * 70)

        for student in students:
            print(f"{student['ID']:<10}{student['Name']:<20}{student['Age']:<8}{student['Department']:<18}{student['Marks']:<10}")

        print("-" * 70)

def search_student():
    sid = input("\nEnter Student ID to Search: ")

    for student in students:
        if student["ID"] == sid:
            print("\nStudent Found")
            print("-" * 30)
            for key, value in student.items():
                print(f"{key}: {value}")
            return

    print("Student not found.")

def update_student():
    sid = input("\nEnter Student ID to Update: ")

    for student in students:
        if student["ID"] == sid:
            print("Enter New Details")
            student["Name"] = input("Name: ")
            student["Age"] = input("Age: ")
            student["Department"] = input("Department: ")
            student["Marks"] = input("Marks: ")
            print("Student updated successfully!")
            return

    print("Student not found.")

def delete_student():
    sid = input("\nEnter Student ID to Delete: ")

    for student in students:
        if student["ID"] == sid:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")

while True:
    print("\n" + "=" * 45)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    print("=" * 45)
    choice = input("Enter your choice (1-6): ")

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
        print("\nThank you for using Student Management System.")
        break
    else:
        print("Invalid choice! Please try again.")