
students = {}
registration_order = []

while True:
    print("\n--- STUDENT COURSE REGISTRATION ---")
    print("1. Register Student")
    print("2. Search Student")
    print("3. Common Courses")
    print("4. Display All Courses")
    print("5. Remove Course")
    print("6. Display All Students")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter student name: ")
        name = name.strip().title()

        if name not in students:
            students[name] = set()
            registration_order.append(name)

        courses = input("Enter courses separated by comma: ")
        courses = courses.split(",")

        for course in courses:
            students[name].add(course.strip().title())

        print("Courses registered successfully!")

    elif choice == 2:
        name = input("Enter student name: ").strip().title()

        if name in students:
            print(name, ":", sorted(students[name]))
        else:
            print("Student not found!")

    elif choice == 3:
        name1 = input("Enter first student: ").strip().title()
        name2 = input("Enter second student: ").strip().title()

        if name1 in students and name2 in students:
            common = students[name1] & students[name2]
            print("Common Courses:", sorted(common))
        else:
            print("Student not found!")

    elif choice == 4:
        all_courses = set()

        for courses in students.values():
            all_courses = all_courses | courses

        print("All Courses:", sorted(all_courses))

    elif choice == 5:
        name = input("Enter student name: ").strip().title()

        if name in students:
            course = input("Enter course to remove: ").strip().title()

            if course in students[name]:
                students[name].remove(course)
                print("Course removed successfully!")
                print(name, ":", sorted(students[name]))
            else:
                print("Course not found!")
        else:
            print("Student not found!")

    elif choice == 6:
        for name in registration_order:
            print(name, ":", sorted(students[name]))

    elif choice == 7:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
