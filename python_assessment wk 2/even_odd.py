# Create a list of numbers from 1 to 10
numbers = list(range(1, 11))

# Use a for loop to check each number
for num in numbers:
    if num % 2 == 0:
        print(f"Even number: {num}")
    else:
        print(f"Odd number: {num}")
