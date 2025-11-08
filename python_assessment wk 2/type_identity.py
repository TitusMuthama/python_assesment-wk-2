# Ask the user to input any value
user_input = input("Enter any value: ")

# Print the raw input
print("Raw input:", user_input)

# Check the data type
if user_input.isdigit():
    value = int(user_input)
    print("Data type:", type(value))
elif user_input.replace('.', '', 1).isdigit() and user_input.count('.') < 2:
    value = float(user_input)
    print("Data type:", type(value))
else:
    value = user_input
    print("Data type:", type(value))
