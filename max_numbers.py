# Program to find the maximum of 2 numbers

# Get input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Find the maximum number
if num1 > num2:
    max_num = num1
else:
    max_num = num2

# Display result
print(f"The maximum number is: {max_num}")
