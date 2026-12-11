#Find the largest and smallest number
numbers = [10, 25, 5, 40, 15, 2]

largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

print("Largest Number:", largest)
print("Smallest Number:", smallest)
print("\n")

#Remove duplicates from a list
numbers = [4, 7, 2, 7, 9, 2]

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("Original List:", numbers)
print("List without duplicates:", unique_numbers)
print("\n")

#Sort a list without using built-in sort
numbers = [5, 2, 8, 1, 3]

for i in range(len(numbers)):
    for j in range(0, len(numbers) - i - 1):

        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print("Sorted List:", numbers)
print("\n")

#Find common elements between two lists
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = []

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("Common Elements:", common)