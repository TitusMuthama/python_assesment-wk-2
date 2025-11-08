# Ask the user to enter their name
name = input("Enter your name: ")

# Ask the user to enter their age and convert it to an integer
age = int(input("Enter your age: "))

# Determine the admission fee based on age
if age < 12:
    fee = 100
elif 12 <= age <= 18:
    fee = 200
else:
    fee = 300

# Display the result
print(f"{name} pays {fee} KES for admission.")
