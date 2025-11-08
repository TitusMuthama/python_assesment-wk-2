# Given lists
colors = ["red", "green", "yellow"]
fruits = ["apple", "banana", "pear"]

# Initialize a counter
count = 0

# Nested for loop to print all color–fruit combinations
for color in colors:
    for fruit in fruits:
        print(f"{color} : {fruit}")
        count += 1

# Print the total number of combinations
print(f"Total combinations: {count}")
