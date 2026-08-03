# Creating a list
fruits = ["apple", "banana", "cherry", "mango"]

# Accessing elements
print(fruits[0])       # apple
print(fruits[-1])      # mango (last item)

# Adding elements
fruits.append("orange")        # add to end
fruits.insert(1, "grape")      # insert at index 1

# Removing elements
fruits.remove("banana")        # remove by value
popped = fruits.pop()          # remove and return last item

# Slicing
print(fruits[1:3])     # elements from index 1 to 2

# Looping
for fruit in fruits:
    print(fruit)

# Useful operations
print(len(fruits))             # number of items
print("apple" in fruits)       # check membership
fruits.sort()                  # sort in place
fruits.reverse()               # reverse order

print(fruits)