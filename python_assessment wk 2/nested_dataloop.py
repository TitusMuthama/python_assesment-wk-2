# Family dictionary
myFamily = {
    "father": {"name": "John", "year": 1985},
    "mother": {"name": "Jane", "year": 1990}
}

# Ask the user to choose a family member
member = input("Enter 'father' or 'mother': ").strip().lower()

# Check and print details
if member in myFamily:
    print(f"Name: {myFamily[member]['name']}")
    print(f"Birth Year: {myFamily[member]['year']}")
else:
    print("Family member not found.")
