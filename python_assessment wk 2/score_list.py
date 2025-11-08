# List of test scores
scores = [65, 88, 42, 90, 73, 55]

# Counters
above_70 = 0
below_or_equal_70 = 0

# Loop through the scores
for score in scores:
    if score > 70:
        above_70 += 1
    else:
        below_or_equal_70 += 1

# Print the results
print("Number of scores above 70:", above_70)
print("Number of scores below or equal to 70:", below_or_equal_70)
