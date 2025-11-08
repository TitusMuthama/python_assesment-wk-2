import random

# Create a list of 7 random integers between 1 and 20
numbers = [random.randint(1, 20) for _ in range(7)]

print("Generated numbers:", numbers)

# Initialize a counter
count = 0

# Use a loop to process each number
for num in numbers:
    if num <= 10:
        continue  # Skip numbers less than or equal to 10
    print(f"Number greater than 10: {num}")
    count += 1

# After the loop, print the total count
print(f"Total numbers greater than 10: {count}")
