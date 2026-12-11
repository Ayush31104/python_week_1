
import json
import os

# Location of the JSON file
FILE_NAME = os.path.join(os.path.dirname(__file__), "students.json")


# Function to load student records
def load_students():

    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:

        students = json.load(file)

    return students


# Function to save student records
def save_students(students):

    with open(FILE_NAME, "w") as file:

        json.dump(students, file, indent=4)


# Function to search for a student using ID
def find_student(student_id):

    students = load_students()

    for student in students:

        if student["student_id"] == student_id:
            return student

    return None
