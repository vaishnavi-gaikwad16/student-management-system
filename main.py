print("===== Student Management System =====")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. search student")
    print("4. update student")
    print("5. delete student")
    print("6. exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")
        with open("students.txt","a")as file:
            file.write(name+ "\n")
        print(name, "added successfully!")

    elif choice == "2":
        print("\nstudent list:")
        with open("students.txt","r") as file:
            data=file.read()
        print(data)
        

    elif choice == "3":
        search = input("Enter student name to search: ")
        with open("students.txt", "r") as file:
            students = file.readlines()

        found = False

        for student in students:
            if student.strip().lower() == search.lower():
                print("Student Found!")
                found = True
                break

        if not found:
            print("Student Not Found!")
    elif choice == "4":
        old_name = input("Enter student name to update: ")
        new_name = input("Enter new name: ")

        with open("students.txt", "r") as file:
            students = file.readlines()

        with open("students.txt", "w") as file:
            for student in students:
                if student.strip().lower() == old_name.lower():
                    file.write(new_name + "\n")
                    print("Student Updated Successfully!")
                else:
                    file.write(student)
    elif choice == "5":
        delete_name = input("Enter student name to delete: ")

        with open("students.txt", "r") as file:
            students = file.readlines()

        with open("students.txt", "w") as file:
            for student in students:
                if student.strip().lower() != delete_name.lower():
                    file.write(student)
                    print("Student Deleted Successfully!")
    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")