# Simple Calculator Program

# This program works with:
# int   -> whole numbers like 5 or -2
# float -> numbers with decimals like 5.5 or -2.3
# We use float() so the calculator can handle both types

print("=== LTS's Simple Calculator ===")  # Just showing a title so that MR PATRICK knows what this is

# Ask the user for the first number
num1 = float(input("Enter first number: "))

# Ask the user for the second number
num2 = float(input("Enter second number: "))

# Show the user the options they can choose from
# Spacer... I just found ou that I can just use print("\nSelect operation:") instead of printing Spacer Separately.
print("\nSelect operation:") 
print("1. Addition (+)")        # Add the numbers
print("2. Subtraction (-)")     # Subtract the numbers
print("3. Multiplication (*)")  # Multiply the numbers
print("4. Division (/)")        # Divide the numbers

# Let the user pick what they want to do
choice = input("Enter choice (1/2/3/4): ")

# Now we check what the user selected
if choice == '1':
    result = num1 + num2            # Add the two numbers together
    print("Result:", result)        # Show the answer

elif choice == '2':
    result = num1 - num2            # Take the second number away from the first
    print("Result:", result)

elif choice == '3':
    result = num1 * num2            # Multiply the two numbers
    print("Result:", result)

elif choice == '4':
    # Before dividing, we make sure we are not dividing by zero
    if num2 == 0:
        print("Error: Division by zero is not allowed")  # This prevents a crash
    else:
        result = num1 / num2        # Do the division
        print("Result:", result)

else:
    # If the user enters something wrong
    print("Invalid operation selected")