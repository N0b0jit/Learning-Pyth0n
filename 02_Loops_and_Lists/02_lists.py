# =================================================================
# MODULE 2: PYTHON - LISTS
# =================================================================
# This file covers:
# 1. Introduction to Lists
# 2. Lists Slicing
# 3. Iteration over Lists
# 4. List Functions/Methods
# 5. List Comprehension
# =================================================================

# -----------------------------------------------------------------
# 1. INTRODUCTION TO LISTS
# -----------------------------------------------------------------
# Lists store multiple items in a single variable. They are ordered and mutable.
fruits = ["apple", "banana", "cherry", "mango"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

print("Original List:", fruits)

# -----------------------------------------------------------------
# 2. LIST SLICING [start:stop:step]
# -----------------------------------------------------------------
# Indexing starts at 0
print("First item:", fruits[0])
print("Last item:", fruits[-1])

# Slicing
print("First two:", fruits[:2])
print("From middle to end:", fruits[1:])
print("Reverse list:", fruits[::-1])

# -----------------------------------------------------------------
# 3. ITERATION OVER LISTS
# -----------------------------------------------------------------
print("\nIterating through fruits:")
for fruit in fruits:
    print("I like", fruit)

# -----------------------------------------------------------------
# 4. LIST FUNCTIONS & METHODS
# -----------------------------------------------------------------
fruits.append("orange")      # Add to end
fruits.insert(1, "grapes")   # Add at specific index
fruits.remove("banana")      # Remove by value
popped = fruits.pop()        # Remove and return last item

print("Updated List:", fruits)
print("Length of list:", len(fruits))
print("Sorted list:", sorted(fruits))

# -----------------------------------------------------------------
# 5. LIST COMPREHENSION (Expert/Modern Way)
# -----------------------------------------------------------------
# Syntax: [expression for item in list if condition]

# Example: Get squares of even numbers from 1 to 10
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_squares = [x**2 for x in nums if x % 2 == 0]
print("\nEven squares:", even_squares)

# TASK: Convert all fruits to uppercase
upper_fruits = [f.upper() for f in fruits]
print("Uppercase fruits:", upper_fruits)

# EXPERT TIP: Lists are 'pass-by-reference'. 
# To copy a list, use list.copy() or slice [:]

# =================================================================
# SUMMARY:
# - Lists are versatile and widely used in Data Analytics.
# - Use slicing to get parts of data.
# - List comprehension makes code shorter and readable.
# =================================================================
