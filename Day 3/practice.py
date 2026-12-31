# Day 3: data types and type conversion

name = "Hridoy"
age = 24
study_hours = 1.5
is_learning_python = True

print("Name:", name, "| Type:", type(name))
print("Age:", age, "| Type:", type(age))
print("Study hours:", study_hours, "| Type:", type(study_hours))
print("Learning Python:", is_learning_python, "| Type:", type(is_learning_python))

first_number = "10"
second_number = "20"
print("With strings:", first_number + second_number)
print("After int conversion:", int(first_number) + int(second_number))

price_text = "20.5"
price = float(price_text)
print("Decimal price:", price)
print("Whole-number part:", int(price))

