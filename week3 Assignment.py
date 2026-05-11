





# 1


# list of 6 random numbers
numbers = [4, 15, 8, 22, 9, 13]

# print index + number using range(len()) note that index starts at 0
print("Index and numbers:")

for x in range(len(numbers)):
    print(x, numbers[x])

# print only numbers greater than 10
print("\n\nNumbers greater than 10:")

for x in range(len(numbers)):
    if numbers[x] > 10:
        print(numbers[x])

# SPACER
print("\n\n")
# 2

# numbers from 1 to 50
for x in range(1, 51): # counts from 1 to 50
    

    # divisible by 4 but NOT divisible by 8
    if x % 4 == 0 and x % 8 != 0:
        print(x)

# SPACER
print("\n\n")

# 3
# Nested loops problem
colors = ['blue', 'green', 'yellow']
objects = ['car', 'house', 'shirt']

for color in colors:

    if color == "green":
        continue  # skip green

    for obj in objects:
        print(color, obj)

#SPACER
print("\n\n")
# 4 another nested loops problem

for T in range(5):

    for E in range(5):
        print("*", end=" ")

    print()
# Diagonal pattern of *
for T in range(5):

    for E in range(5):

        if T == E:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()


# Spacer
print("\n\n")

scores1 = [10, 20, 30] 
scores2 = [5, 15, 25]

# print sum of each pair
for s1 in scores1:

    for s2 in scores2:

        total = s1 + s2
        print(s1, "+", s2, "=", total)

# print only sums greater than 30
print("\n\nSums greater than 30:")

for s1 in scores1:

    for s2 in scores2:

        total = s1 + s2

        if total > 30:
            print(total)


# This was very challenging especially diagonal stars