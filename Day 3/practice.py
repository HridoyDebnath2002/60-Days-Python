# Day 3: data types and type conversion
# Run this file first, then change the values yourself.

name = "Hridoy"
age = 24
study_hours = 1.5
is_learning_python = True

print("Name:", name, "| Type:", type(name))
print("Age:", age, "| Type:", type(age))
print("Study hours:", study_hours, "| Type:", type(study_hours))
print("Learning Python:", is_learning_python, "| Type:", type(is_learning_python))

# input() returns a string. These are example input values.
first_number = "10"
second_number = "20"
print("With strings:", first_number + second_number)
print("After int conversion:", int(first_number) + int(second_number))

price_text = "20.5"
price = float(price_text)
print("Decimal price:", price)
print("Whole-number part:", int(price))

# Practice: try input() with your own values.
# first = int(input("Enter first number: "))
# second = int(input("Enter second number: "))
# print("Total:", first + second)
