# ==================================================
# STUDENT MANAGEMENT SYSTEM
# ==================================================

import csv

# Dictionary to store student records
students = {}

# Calculate percentage and grade
def calculate_grade(marks):

    percentage = sum(marks) / len(marks)

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B+"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "Fail"

    return percentage, grade

# Assign ranks according to percentage
def assign_ranks():

    sorted_students = sorted(
        students.items(),
        key=lambda item: item[1]["percentage"],
        reverse=True
    )

    rank = 1

    for roll, data in sorted_students:
        data["rank"] = rank
        rank += 1

# Save data into CSV file
def save_data():

    assign_ranks()

    with open("students.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Roll", "Name", "Marks", "Percentage", "Grade", "Rank"]
        )

        for roll, data in students.items():

            marks_text = ",".join(map(str, data["marks"]))

            writer.writerow([
                roll,
                data["name"],
                marks_text,
                data["percentage"],
                data["grade"],
                data["rank"]
            ])

# Load data from CSV file
def load_data():

    try:

        with open("students.csv", "r") as file:

            reader = csv.reader(file)

            next(reader)

            for row in reader:

                students[int(row[0])] = {
                    "name": row[1],
                    "marks": list(map(float, row[2].split(","))),
                    "percentage": float(row[3]),
                    "grade": row[4],
                    "rank": int(row[5])
                }

    except FileNotFoundError:
        pass

# Add a new student
def add_student():

    try:

        roll = int(input("Enter Roll Number : "))

        if roll in students:
            print("Roll Number already exists.")
            return

        name = input("Enter Student Name : ")

        marks = []

        for i in range(1, 6):
            mark = float(input(f"Enter Marks of Subject {i} : "))
            marks.append(mark)

        percentage, grade = calculate_grade(marks)

        students[roll] = {
            "name": name,
            "marks": marks,
            "percentage": percentage,
            "grade": grade,
            "rank": 0
        }

        save_data()

        print("\nRecord Added Successfully!")

    except ValueError:
        print("Invalid Input.")

# Display all students
def view_students():

    if not students:
        print("No Records Found.")
        return

    assign_ranks()

    print("\n" + "=" * 60)
    print("               STUDENT RECORDS")
    print("=" * 60)

    for roll, data in students.items():

        print("-" * 60)
        print("Roll Number :", roll)
        print("Name        :", data["name"])
        print("Marks       :", data["marks"])
        print("Percentage  :", round(data["percentage"], 2), "%")
        print("Grade       :", data["grade"])
        print("Rank        :", data["rank"])
        print("-" * 60)

# Search student by roll number
def search_student():

    try:

        roll = int(input("Enter Roll Number : "))

        if roll in students:

            data = students[roll]

            print("\nStudent Found")
            print("-" * 40)
            print("Name       :", data["name"])
            print("Marks      :", data["marks"])
            print("Percentage :", round(data["percentage"], 2))
            print("Grade      :", data["grade"])
            print("Rank       :", data["rank"])

        else:
            print("Student Not Found.")

    except ValueError:
        print("Invalid Input.")

# Update student record
def update_student():

    try:

        roll = int(input("Enter Roll Number : "))

        if roll not in students:
            print("Student Not Found.")
            return

        name = input("Enter New Name : ")

        marks = []

        for i in range(1, 6):
            mark = float(input(f"Enter New Marks of Subject {i} : "))
            marks.append(mark)

        percentage, grade = calculate_grade(marks)

        students[roll] = {
            "name": name,
            "marks": marks,
            "percentage": percentage,
            "grade": grade,
            "rank": 0
        }

        save_data()

        print("Record Updated Successfully!")

    except ValueError:
        print("Invalid Input.")

# Delete a student record
def delete_student():

    try:

        roll = int(input("Enter Roll Number : "))

        if roll in students:

            del students[roll]

            save_data()

            print("Record Deleted Successfully!")

        else:
            print("Student Not Found.")

    except ValueError:
        print("Invalid Input.")

# Sort students by percentage
def sort_students():

    if not students:
        print("No Records Found.")
        return

    sorted_data = sorted(
        students.items(),
        key=lambda item: item[1]["percentage"],
        reverse=True
    )

    print("\nStudents Sorted By Percentage\n")

    for roll, data in sorted_data:

        print(
            f"Roll: {roll} | "
            f"Name: {data['name']} | "
            f"Percentage: {data['percentage']:.2f}%"
        )

# Generate class report
def class_report():

    if not students:
        print("No Records Found.")
        return

    total_students = len(students)

    total_percentage = 0

    pass_count = 0
    fail_count = 0

    topper = max(
        students.items(),
        key=lambda item: item[1]["percentage"]
    )

    for data in students.values():

        total_percentage += data["percentage"]

        if data["grade"] == "Fail":
            fail_count += 1
        else:
            pass_count += 1

    average_percentage = total_percentage / total_students

    print("\n" + "=" * 50)
    print("              CLASS REPORT")
    print("=" * 50)

    print("Total Students :", total_students)
    print("Topper         :", topper[1]["name"])
    print("Top Percentage :", round(topper[1]["percentage"], 2))
    print("Class Average  :", round(average_percentage, 2))
    print("Pass Students  :", pass_count)
    print("Fail Students  :", fail_count)

    print("=" * 50)

# Display menu
def show_menu():

    print("\n")
    print("=" * 50)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort By Percentage")
    print("7. Class Report")
    print("8. Exit")

# Main Program
load_data()

while True:

    show_menu()

    try:

        choice = int(input("\nEnter Choice : "))

        if choice == 1:
            add_student()

        elif choice == 2:
            view_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            update_student()

        elif choice == 5:
            delete_student()

        elif choice == 6:
            sort_students()

        elif choice == 7:
            class_report()

        elif choice == 8:
            print("\nThank You!")
            break

        else:
            print("Please Enter a Valid Choice.")

    except ValueError:
        print("Please Enter Numbers Only.")