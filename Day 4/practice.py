# Day 4: basic operators
a = 25
b = 4

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Remainder:", a % b)
print("Power:", b ** 2)

quantity = 3
unit_price = 150
total = quantity * unit_price
credit_limit = 400

print("Order total:", total)
print("Over credit limit?", total > credit_limit)
print("Within limit?", total <= credit_limit)

has_approval = False
can_place_order = total <= credit_limit or has_approval
print("Can place order:", can_place_order)

# Try changing has_approval to True and see what changes.
