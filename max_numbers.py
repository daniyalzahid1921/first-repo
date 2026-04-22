# Program to find the maximum of 10 numbers

numbers = []

# Get 10 numbers from user
for i in range(1, 11):
    num = float(input(f"Enter number {i}: "))
    numbers.append(num)

# Find the maximum number
max_num = max(numbers)

# Display result
print(f"\nThe numbers entered: {numbers}")
print(f"The maximum number is: {max_num}")
