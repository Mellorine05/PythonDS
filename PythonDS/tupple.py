# Creating a tuple
fruits = ("apple", "banana", "cherry")

# Single-element tuple needs a trailing comma
single = ("apple",)     # without the comma, it's just a string in parentheses

# Accessing elements
print(fruits[0])        # apple
print(fruits[-1])       # cherry (last item)

# Slicing
print(fruits[0:2])      # ('apple', 'banana')

# Tuples are immutable — this will raise an error:
# fruits[0] = "mango"   # ❌ TypeError

# Looping
for fruit in fruits:
    print(fruit)

# Useful operations
print(len(fruits))              # number of items
print("apple" in fruits)        # True
print(fruits.count("apple"))    # count occurrences
print(fruits.index("banana"))   # find index

# Unpacking
a, b, c = fruits
print(a, b, c)           # apple banana cherry

# Tuples can hold mixed types
mixed = (1, "hello", 3.14, True)