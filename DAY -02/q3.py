# Q3: Swap two variables (with and without temp variable)

print("=== Method 1: Swap Using Temporary Variable ===")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Before swap: a = {a}, b = {b}")

temp = a
a = b
b = temp

print(f"After swap: a = {a}, b = {b}")

print("\n=== Method 2: Swap Without Temporary Variable ===")
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print(f"Before swap: x = {x}, y = {y}")

x, y = y, x

print(f"After swap: x = {x}, y = {y}")
