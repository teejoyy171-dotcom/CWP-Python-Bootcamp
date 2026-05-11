# =========================================================
# COHORT 2 WEEK 2 (DAY 2) ASSIGNMENT
# TOPIC: Loops, Conditions, Lists, Strings
# =========================================================

# NOTE:
# SPACER: is used to separate sections for better readability.
# We use: print("\n\n") between sections.

# 1. Print fruits except 'Apple'
print("\n\n")  # Spacer
print("1. Fruits except Apple:")

fruits = ["Apple", "Banana", "Mango", "Orange", "Pineapple"]

for fruit in fruits:
    # Only print fruits that are NOT Apple
    if fruit != "Apple":
        print(fruit)


# 2. Special message for Juice
print("\n\n")  # Spacer
print("2. Drink messages:")

drinks = ["Water", "Juice", "Soda", "Tea"]

for drink in drinks:
    # If drink is Juice, print special message
    if drink == "Juice":
        print("I love this drink!")
    else:
        print(drink)


# 3. Print each letter of a word
print("\n\n")  # Spacer
print("3. Letters in word:")

word = "success"

for letter in word:
    # Print each letter on a new line
    print(letter)


# 4. Skip the letter 'e'
print("\n\n")  # Spacer
print("4. Skip letter 'e':")

word = "success"

for letter in word:
    # Skip 'e' using continue
    if letter == "e":
        continue
    print(letter)


# 5. Numbers from 5 to 15
print("\n\n")  # Spacer
print("5. Numbers from 5 to 15:")

for i in range(5, 16):
    print(i)


# 6. Numbers divisible by 3 between 1 and 30
print("\n\n")  # Spacer
print("6. Numbers divisible by 3:")

for i in range(1, 31):
    # Check divisibility
    if i % 3 == 0:
        print(i)


# 7. Names longer than 4 characters
print("\n\n")  # Spacer
print("7. Names longer than 4 characters:")

names = ["John", "Alexander", "Mary", "Christopher", "Ben"]

for name in names:
    # Only print names longer than 4 letters
    if len(name) > 4:
        print(name)


# 8. Count letter 'o'
print("\n\n")  # Spacer
print("8. Count letter 'o':")

word = "zoology"
count = 0

for letter in word:
    # Count each 'o'
    if letter == "o":
        count += 1

print("Number of 'o':", count)


# 9. Countdown from 10 to 1
print("\n\n")  # Spacer
print("9. Countdown from 10 to 1:")

for i in range(10, 0, -1):
    print(i)


# 10. Stop at third item
print("\n\n")  # Spacer
print("10. Stop at third item:")

items = ["Pen", "Book", "Laptop", "Phone", "Bag"]

for i in range(len(items)):
    # Stop loop at index 2 (third item)
    if i == 2:
        break
    print(items[i])