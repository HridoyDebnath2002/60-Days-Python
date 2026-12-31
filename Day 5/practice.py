# Day 5: if, elif and else
# A small example using dummy dealer amounts.

outstanding = 350
new_order = 150
credit_limit = 1000

if new_order < 0:
    print("Invalid order amount")
elif outstanding + new_order > credit_limit:
    print("Order exceeds the credit limit")
elif outstanding + new_order == credit_limit:
    print("Order will reach the exact credit limit")
else:
    print("Order is within the credit limit")

number = -3
if number > 0:
    print("Positive number")
elif number == 0:
    print("Zero")
else:
    print("Negative number")

# Change the values above and run again.
