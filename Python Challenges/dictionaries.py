#Count character frequency in a string
text = "banana"

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("Character Frequency:", frequency)
print("\n")

#Merge two dictionaries
dict1 = {"name": "Rahul", "age": 21}
dict2 = {"course": "Python", "city": "Bhubaneswar"}

dict1.update(dict2)

print("Merged Dictionary:", dict1)
print("\n")

#Find the key with the maximum value
marks = {
    "Rahul": 85,
    "Aman": 92,
    "Rohit": 78,
    "Priya": 95
}

highest_key = max(marks, key=marks.get)

print("Student with Highest Marks:", highest_key)
print("Highest Marks:", marks[highest_key])
print("\n")

#Create a student marks dictionary and calculate averages
students = {
    "Rahul": [80, 85, 90],
    "Aman": [75, 80, 85],
    "Priya": [90, 95, 92]
}

for name, marks in students.items():

    total = sum(marks)
    average = total / len(marks)

    print("Student:", name)
    print("Total Marks:", total)
    print("Average Marks:", average)
    print()