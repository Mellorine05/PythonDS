# Creating a set
fruits = {"apple", "banana", "cherry"}

# Sets automatically remove duplicates
numbers = {1, 2, 2, 3, 3, 3, 4}
print(numbers)   # {1, 2, 3, 4}

# Adding elements
fruits.add("mango")

# Removing elements
fruits.remove("banana")     # raises error if not found
fruits.discard("kiwi")      # no error if not found

# Checking membership
print("apple" in fruits)    # True

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # union → {1, 2, 3, 4, 5, 6}
print(a & b)   # intersection → {3, 4}
print(a - b)   # difference → {1, 2}
print(a ^ b)   # symmetric difference → {1, 2, 5, 6}

# Looping
for fruit in fruits:
    print(fruit)

print(len(fruits))          # number of items