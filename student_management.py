
students = []

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))

        student = {
            "id": student_id,
            "name": name,
            "age": age,
            "marks": marks
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No student records found.")
        else:
            for student in students:
                print(student)

    elif choice == "3":
        search_id = input("Enter Student ID: ")
        found = False

        for student in students:
            if student["id"] == search_id:
                print("Student Found:", student)
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "4":
        update_id = input("Enter Student ID: ")

        for student in students:
            if student["id"] == update_id:
                student["name"] = input("Enter New Name: ")
                student["age"] = int(input("Enter New Age: "))
                student["marks"] = float(input("Enter New Marks: "))
                print("Student updated successfully!")
                break
        else:
            print("Student not found.")

    elif choice == "5":
        delete_id = input("Enter Student ID: ")
        for student in students:
            if student["id"] == delete_id:
                students.remove(student)
                print("Student deleted successfully!")
                break
        else:
            print("Student not found.")

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
