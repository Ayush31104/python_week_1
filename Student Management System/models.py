
class Student:

    def __init__(self, student_id, name, age, course, marks):

        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    # Function to display student details
    def display_details(self):

        print("----------------------------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("Marks:", self.marks)
        print("----------------------------")

    # Convert student object into dictionary
    def to_dict(self):

        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }
