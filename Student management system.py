students = {}

while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")
        dept = input("Enter Department: ")
        students[name] = dept
        print("Student Added Successfully!")

    elif choice == "2":
        print("\nStudent Records")
        for name, dept in students.items():
            print(name, "-", dept)

    elif choice == "3":
        name = input("Enter Student Name to Search: ")
        if name in students:
            print(name, "-", students[name])
        else:
            print("Student Not Found")

    elif choice == "4":
        name = input("Enter Student Name to Delete: ")
        if name in students:
            del students[name]
            print("Student Deleted")
        else:
            print("Student Not Found")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")