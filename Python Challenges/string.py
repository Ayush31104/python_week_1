#Reverse a string
text = "python internship"

reversed_text = text[::-1]

print("Original String:", text)
print("Reversed String:", reversed_text)
print("\n")

#Count vowels in a sentence
text = "Hello Python Programming"

count = 0

for char in text:
    if char.lower() in "aeiou":
        count += 1

print("Number of vowels:", count)
print("\n")

#Check whether a string is a palindrome
text = input("Enter a word: ")

if text == text[::-1]:
    print("It is a Palindrome")
else:
    print("It is not a Palindrome")
print("\n")

#Convert sentence case
text = "hello python programming"

new_text = text.capitalize()

print("Original Sentence:", text)
print("Sentence Case:", new_text)