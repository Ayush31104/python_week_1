
from models import Student
from utils import load_students, save_students, find_student


# Function to add a new student
def add_student():

    print("\n--- Add New Student ---")

    students = load_students()

    student_id = input("Enter Student ID: ").strip()

    # Check whether student ID already exists
    if find_student(student_id) is not None:
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ").strip()
    course = input("Enter Course: ").strip()

    if not student_id or not name or not course:
        print("Student ID, name and course cannot be empty!")
        return

    try:
        age = int(input("Enter Student Age: "))

        marks = float(input("Enter Student Marks: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Please enter valid numeric values!")
        return

    # Create a student object
    student = Student(student_id, name, age, course, marks)

    # Add student details to the list
    students.append(student.to_dict())

    # Save records
    save_students(students)

    print("Student added successfully!")


# Function to view all students
def view_students():

    print("\n--- All Students ---")

    students = load_students()

    if len(students) == 0:
        print("No student records found!")
        return

    for student_data in students:

        student = Student(
            student_data["student_id"],
            student_data["name"],
            student_data["age"],
            student_data["course"],
            student_data["marks"]
        )

        student.display_details()


# Function to search for a student
def search_student():

    print("\n--- Search Student ---")

    student_id = input("Enter Student ID: ").strip()

    student_data = find_student(student_id)

    if student_data is None:
        print("Student not found!")

    else:

        student = Student(
            student_data["student_id"],
            student_data["name"],
            student_data["age"],
            student_data["course"],
            student_data["marks"]
        )

        student.display_details()


# Function to update student details
def update_student():

    print("\n--- Update Student ---")

    student_id = input("Enter Student ID: ").strip()

    students = load_students()

    for student in students:

        if student["student_id"] == student_id:

            print("Student found!")
            print("Enter new details:")

            name = input("Enter New Name: ").strip()
            age = input("Enter New Age: ").strip()
            course = input("Enter New Course: ").strip()
            marks = input("Enter New Marks: ").strip()

            try:

                if name:
                    student["name"] = name

                if age:
                    new_age = int(age)

                    if new_age <= 0:
                        print("Age must be greater than zero!")
                        return

                    student["age"] = new_age

                if course:
                    student["course"] = course

                if marks:
                    new_marks = float(marks)

                    if new_marks < 0 or new_marks > 100:
                        print("Marks must be between 0 and 100!")
                        return

                    student["marks"] = new_marks

            except ValueError:
                print("Please enter valid age and marks!")
                return

            save_students(students)

            print("Student details updated successfully!")
            return

    print("Student not found!")


# Function to delete a student
def delete_student():

    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID: ").strip()

    students = load_students()

    for student in students:

        if student["student_id"] == student_id:

            students.remove(student)

            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found!")


# Function to calculate average marks
def calculate_average():

    print("\n--- Student Marks Average ---")

    students = load_students()

    if len(students) == 0:
        print("No student records found!")
        return

    total_marks = 0

    for student in students:
        total_marks += float(student["marks"])

    average = total_marks / len(students)

    print("Total Students:", len(students))
    print("Average Marks:", round(average, 2))


# Main menu function
def main():

    while True:

        print("\n==============================")
        print("    STUDENT MANAGEMENT SYSTEM")
        print("==============================")

        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student Details")
        print("5. Delete Student")
        print("6. Calculate Average Marks")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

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
            calculate_average()

        elif choice == "7":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Start the application
if __name__ == "__main__":
    main()
