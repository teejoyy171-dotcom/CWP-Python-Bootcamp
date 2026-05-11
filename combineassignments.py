# Combined Conditional Statements Program

print("=== Choose a Program ===")  # Display a title to the user
print("1. Smart Security System")  # Option 1
print("2. Online Shopping Checker")  # Option 2
print("3. Traffic Light Simulator")  # Option 3
print("4. Exam Eligibility")  # Option 4
print("5. Weather Decision Maker")  # Option 5

choice = input("Enter your choice (1-5): ")  # Get user input as text (string)

# ---------------------------
# Option 1: Smart Security System
# ---------------------------
if choice == '1':  # Check if user selected option 1

    has_keycard = True  # Boolean value (True or False)
    knows_password = True  # Boolean value
    is_admin = False  # Boolean value

    # Check access using AND and OR conditions
    if (has_keycard and knows_password) or is_admin:  # Logical condition
        print("Access granted")  # Output if condition is True
    else:
        print("Access denied")  # Output if condition is False


# ---------------------------
# Option 2: Online Shopping Checker
# ---------------------------
elif choice == '2':  # Check if user selected option 2

    has_items_in_cart = True  # Boolean: does user have items?
    payment_successful = False  # Boolean: did payment go through?

    # Both conditions must be True to checkout
    if has_items_in_cart and payment_successful:  # AND condition
        print("Checkout successful")  # If both are True
    else:
        # Explain why checkout failed
        if not has_items_in_cart:  # NOT means the opposite (False becomes True)
            print("Cart is empty")  # Message if cart is empty
        elif not payment_successful:  # Check if payment failed
            print("Payment failed")  # Message if payment failed


# ---------------------------
# Option 3: Traffic Light Simulator
# ---------------------------
elif choice == '3':  # Check if user selected option 3

    light_color = "red"  # String value (text)

    # Compare the value of light_color
    if light_color == "red":  # Check if equal to "red"
        print("Stop")  # Action for red light
    elif light_color == "yellow":  # Check if equal to "yellow"
        print("Get ready to stop")  # Action for yellow light
    elif light_color == "green":  # Check if equal to "green"
        print("Go")  # Action for green light
    else:
        print("Invalid color")  # If value does not match any option


# ---------------------------
# Option 4: Exam Eligibility
# ---------------------------
elif choice == '4':  # Check if user selected option 4

    attendance = 70  # Integer (whole number)
    fees_paid = False  # Boolean value

    # Student must meet BOTH conditions
    if attendance > 75 and fees_paid:  # Compare number and check boolean
        print("You can write the exam")  # If both conditions are True
    else:
        # Show reasons if not allowed
        if attendance <= 75:  # Check if attendance is too low
            print("Attendance is too low")
        if not fees_paid:  # Check if fees are not paid
            print("Fees not paid")


# ---------------------------
# Option 5: Weather Decision Maker
# ---------------------------
elif choice == '5':  # Check if user selected option 5

    is_sunny = False  # Boolean value
    is_windy = True  # Boolean value
    is_raining = True  # Boolean value

    # Combine multiple conditions
    if is_sunny and not is_windy:  # Sunny and not windy
        print("Good day to go outside")
    elif is_raining and is_windy:  # Rainy and windy
        print("Stay home")
    elif is_raining:  # Only raining
        print("Take an umbrella")
    else:
        print("Weather is okay")


# ---------------------------
# Invalid Option
# ---------------------------
else:
    print("Invalid choice")  # If user enters something outside 1-5