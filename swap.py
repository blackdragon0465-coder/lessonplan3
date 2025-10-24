a = int(input("Enter first no: "))
b = int(input("Enter second no: "))

print(f"Before swapping: a = {a}, b = {b}")

a = a + b
b = a - b
a = a - b

print(f"After swapping: a = {a}, b = {b}")
