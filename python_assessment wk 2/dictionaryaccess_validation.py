# Initial user profile
user_profile = {
    "name": "Titus Muthama",
    "email": "titus@muthama.com",
    "verified": False
}

# Ask the user about verification
user_input = input("Has the user verified their account? (yes/no): ").strip().lower()

# Update profile based on input
if user_input == "yes":
    user_profile["verified"] = True
    print("Updated user profile:", user_profile)
else:
    print("Verification pending.")
