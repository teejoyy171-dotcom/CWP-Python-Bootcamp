clothes = ["shirt", "pants", "jacket", "hat", "shoes"]
for x in range(len(clothes)):   
     print(x+1, clothes[x])  # Print the index (starting from 2) and the item in the list
     
    

# Nested loops example
colors = ["red", "blue", "green"]
clothes = ["shirt", "pants", "jacket"]


for a in range(len(clothes)):
    for e in range(len(colors)):
       # print(colors[e], clothes[a])  # Print each clothing item with each color
       pass  # This does nothing, it's just a placeholder to show where code would go

candies_flavors = ["chocolate", "Mint", "Grape"]
names = ["Stumbo", "Yougetta", "Pin Pop"]

for a in range(len(candies_flavors)):
    for e in range(len(names)):
        print(names[e], candies_flavors[a])



# We are counting from 1 to 50 in using 5
for i in range(1, 51, 5):  # Start at 1, go up to 50, counting by 5
    print(i)


# Nested loops with a step using football teams and their scores (just the possible results)
teams = ["Team A", "Team B"]
for a in range(1, 5, 1):  #  counts from 1 to 4, stepping by 1
    for e in range(0, 5):  #  counts from 0 to 4
       # print(f"Team A: {a}, Team B: {e}")
       pass



for i in range(5):

    for j in range(5):

        if i == j:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
        


for x in range(10):
    for y in range(10):
        if x == y:
            print("?", end=" ")
        else:
            print(" ", end=" ")
    print()
    