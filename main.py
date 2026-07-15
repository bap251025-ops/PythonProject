import csv
from student import Student


def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")

    s = Student(roll, name, age)

    with open("students.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([s.get_roll_no(), s.get_name(), s.get_age()])

    print("Student Added Successfully!")


def view_students():
    with open("students.csv", "r") as file:
        reader = csv.reader(file)

        print("{:<10} {:<20} {:<5}".format("ID", "Name", "Age"))
        print("-" * 40)

        for row in reader:
            print("{:<10} {:<20} {:<5}".format(*row))


def search_student():
    roll = input("Enter Roll No: ")

    try:
        with open("students.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) > 0 and row[0] == roll:
                    print("\nStudent Found")
                    print("Roll No:", row[0])
                    print("Name:", row[1])
                    print("Age:", row[2])
                    return

            print("Student Not Found!")

    except FileNotFoundError:
        print("No Records Found!")


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")