class Student:
    all_students = []

    def __init__(self, student_id, name, age, course, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    # Display one student
    def view_student(self):
        print(
            f"ID: {self.student_id} | "
            f"Name: {self.name} | "
            f"Age: {self.age} | "
            f"Course: {self.course} | "
            f"Marks: {self.marks}"
        )

    # Find student by ID
    @classmethod
    def find_student(cls, student_id):
        for student in cls.all_students:
            if student.student_id == student_id:
                return student

        return None

    # Add student
    @classmethod
    def add_student(cls):
        print("\n--- Add Student ---")

        student_id = input("Enter Student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty.")
            return

        if cls.find_student(student_id):
            print("Student ID already exists.")
            return

        name = input("Enter Name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        try:
            age = int(input("Enter Age: "))

            if age <= 0:
                print("Age must be greater than 0.")
                return

            course = input("Enter Course: ").strip()

            if not course:
                print("Course cannot be empty.")
                return

            marks = float(input("Enter Marks: "))

            if not 0 <= marks <= 100:
                print("Marks must be between 0 and 100.")
                return

        except ValueError:
            print("Invalid input. Please enter correct values.")
            return

        student = cls(student_id, name, age, course, marks)
        cls.all_students.append(student)

        print(f"Student {name} added successfully.")

    # View all students
    @classmethod
    def view_students(cls):
        print("\n--- List of Students ---")

        if not cls.all_students:
            print("No students found.")
            return

        for student in cls.all_students:
            student.view_student()

    # Search student
    @classmethod
    def search_student(cls):
        student_id = input("Enter Student ID to search: ").strip()

        student = cls.find_student(student_id)

        if student:
            print("\nStudent found:")
            student.view_student()
        else:
            print("Student not found.")

    # Update student
    @classmethod
    def update_student(cls):
        student_id = input("Enter Student ID to update: ").strip()

        student = cls.find_student(student_id)

        if student is None:
            print("Student not found.")
            return

        print("\nCurrent student details:")
        student.view_student()

        print("\nLeave a field blank to keep its current value.")

        name = input("Enter new Name: ").strip()

        if name:
            student.name = name

        age = input("Enter new Age: ").strip()

        if age:
            try:
                age = int(age)

                if age <= 0:
                    print("Age must be greater than 0.")
                    return

                student.age = age

            except ValueError:
                print("Invalid age.")
                return

        course = input("Enter new Course: ").strip()

        if course:
            student.course = course

        marks = input("Enter new Marks: ").strip()

        if marks:
            try:
                marks = float(marks)

                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100.")
                    return

                student.marks = marks

            except ValueError:
                print("Invalid marks.")
                return

        print("Student updated successfully.")

    # Delete student
    @classmethod
    def delete_student(cls):
        student_id = input("Enter Student ID to delete: ").strip()

        student = cls.find_student(student_id)

        if student is None:
            print("Student not found.")
            return

        print("\nStudent details:")
        student.view_student()

        confirm = input("Confirm deletion? (y/n): ").lower().strip()

        if confirm == "y":
            cls.all_students.remove(student)
            print("Student deleted successfully.")
        else:
            print("Deletion cancelled.")


# Main menu
def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            Student.add_student()
        elif choice == "2":
            Student.view_students()
        elif choice == "3":
            Student.search_student()
        elif choice == "4":
            Student.update_student()
        elif choice == "5":
            Student.delete_student()
        elif choice == "6":
            print("Exiting Student Management System...")
            break
        else:
            print("Invalid choice. Please select 1 to 6.")

if __name__ == "__main__":
    menu()
