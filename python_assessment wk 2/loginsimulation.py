# Set stored login details
stored_email = "titus@muthama.com"
stored_password = "12345"

# Ask the user for their email and password
email = input("Enter your email: ")
password = input("Enter your password: ")

# Check if both email and password match
if email == stored_email and password == stored_password:
    print("Login successful!")
else:
    print("Invalid credentials!")
