# Calculator Program using User Input

print("=" * 40)
print("        SIMPLE CALCULATOR")
print("=" * 40)

# Get first number from user
num1 = float(input("\nEnter first number: "))

# Get second number from user
num2 = float(input("Enter second number: "))

# Display available operations
print("\nAvailable operations:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Get operation from user
operation = input("\nEnter operation (+, -, *, /): ")

# Perform calculation based on operation
if operation == '+':
    result = num1 + num2
    print(f"\n{num1} + {num2} = {result}")
elif operation == '-':
    result = num1 - num2
    print(f"\n{num1} - {num2} = {result}")
elif operation == '*':
    result = num1 * num2
    print(f"\n{num1} * {num2} = {result}")
elif operation == '/':
    if num2 == 0:
        print("\nError: Cannot divide by zero!")
    else:
        result = num1 / num2
        print(f"\n{num1} / {num2} = {result}")
else:
    print("\nError: Invalid operation!")

print("=" * 40)
