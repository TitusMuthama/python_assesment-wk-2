# Ask the user to input their test score
score = int(input("Enter your test score (0–100): "))
# Use conditional statements to determine the result
if 80 <= score <= 100:
    print("Excellent")
elif 50 <= score <= 79:
    print("Good")
elif 0 <= score <= 49:
    print("Needs Improvement")
else:
    print("Invalid score entered.")
