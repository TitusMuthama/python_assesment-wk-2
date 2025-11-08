# Correct password
correct_password = "pass123"
# Maximum number of attempts
max_attempts = 3
# Counter for attempts
attempts = 0

# Loop until max attempts reached
while attempts < max_attempts:
    # Ask user for password
    password = input("Enter your password: ")
    
    if password == correct_password:
        print("Access granted")
        break  # Exit loop if correct
    else:
        attempts += 1
        if attempts < max_attempts:
            print("Wrong password, try again")
        else:
            print("Account locked.")
