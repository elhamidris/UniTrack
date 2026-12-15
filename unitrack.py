
students = []

while True:
    print("\n===== UNITRACK =====")
    print("1. Register student")
    print("2. View students")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        department = input("Enter department: ")
        gpa = float(input("Enter GPA: "))

        student = {
            "name": name,
            "age": age,
            "department": department,
            "gpa": gpa
        }

        students.append(student)
        print("Student registered successfully!")

    elif choice == "2":
        print("\n===== REGISTERED STUDENTS =====")

        if len(students) == 0:
            print("No students registered yet.")
        else:
            for student in students:
                print("--------------------")
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Department:", student["department"])
                print("GPA:", student["gpa"])

    elif choice == "3":
        print("Thank you for using UniTrack!")
        break

    else:
        print("Invalid choice. Try again.")
