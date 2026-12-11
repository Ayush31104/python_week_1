# Python Student Management System

## Overview

The Student Management System is a simple Python-based application designed to manage student records.

It allows users to add, view, search, update, and delete student information. It also calculates the average marks of all registered students.

The project uses Object-Oriented Programming (OOP) concepts and JSON file handling to store student records.

## Project Structure

```text
student_management_system/
│
├── main.py
├── models.py
├── utils.py
├── students.json
└── README.md
```

Note: `students.json` is automatically created when the first student record is saved.

## Features

1. **Add New Student:** Add student ID, name, age, course, and marks.
2. **View All Students:** Display all registered student records.
3. **Search Student:** Search for a student using their unique ID.
4. **Update Student Details:** Modify existing student information.
5. **Delete Student:** Remove a student record using their ID.
6. **Calculate Average Marks:** Calculate the average marks of all registered students.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON File Handling
- Python Modules: `json`, `os`

## How to Run the Project

**Step 1:** Make sure Python is installed on your computer.

**Step 2:** Open the project folder in VS Code.

**Step 3:** Open the terminal inside the `student_management_system` folder.

**Step 4:** Execute the following command:

```bash
python main.py
```

**Step 5:** Select an option from the menu to manage student records.

## Data Storage

All student records are stored in `students.json`.

Each student record contains:
- Student ID
- Name
- Age
- Course
- Marks

The JSON file ensures that student records remain saved even after closing the application.

## Concepts Used

- Classes and Objects
- Constructors
- Functions
- Lists and Dictionaries
- Loops and Conditional Statements
- File Handling
- JSON Operations
- Exception Handling
- Basic Data Validation

## Learning Objectives

The main objective of this project is to understand Object-Oriented Programming, practice Python fundamentals, and learn how to store and manage data using file handling.

## Conclusion

This project demonstrates how basic Python programming concepts can be used to develop a simple application for managing student records.

**Language:** Python 3

**Project:** Python Week 1 Assignment