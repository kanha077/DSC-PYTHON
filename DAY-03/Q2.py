# Program to Check if a Number is Even or Odd

print("=" * 40)
print("   EVEN or ODD CHECKER")
print("=" * 40)

# Get number from user
num = int(input("\nEnter a number: "))

# Check if number is even or odd
if num % 2 == 0:
    print(f"\n{num} is an EVEN number")
else:
    print(f"\n{num} is an ODD number")

print("=" * 40)
