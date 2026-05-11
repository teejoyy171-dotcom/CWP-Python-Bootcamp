# Percentage Calculator App

# This program calculates a percentage of a number.
# Example: 20% of 100 = (20/100) * 100 = 20

# We use float so the program can handle:
# - whole numbers (e.g. 100)
# - decimal numbers (e.g. 100.5)

# Ask the user to enter the main number
number = float(input("Enter a number: "))

# Ask the user to enter the percentage they want to calculate
percentage = float(input("Enter percentage value: "))

# Convert percentage into decimal form and calculate result
# We divide by 100 because percentages are based on 100
result = (percentage / 100) * number

# Display the final calculated result
print("Result:", result)