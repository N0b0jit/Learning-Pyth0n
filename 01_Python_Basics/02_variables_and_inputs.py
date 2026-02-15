# =================================================================
# MODULE 1: PYTHON BASICS - COMMENTS, VARIABLES, DATATYPES & INPUTS
# =================================================================
# This file covers:
# 1. Comments
# 2. Variables
# 3. Datatypes
# 4. User-Inputs
# =================================================================

# -----------------------------------------------------------------
# 1. COMMENTS
# -----------------------------------------------------------------
# This is a single-line comment. Python ignores this line.

"""
This is a multi-line comment (Docstring).
Used for long explanations.
"""

# -----------------------------------------------------------------
# 2. VARIABLES
# -----------------------------------------------------------------
# Variables are containers for storing data values.
# Rules: Must start with a letter or underscore, cannot start with a number.

name = "Nobojit"  # String
age = 25           # Integer
height = 5.8       # Float
is_learning = True # Boolean

# You can print them
print("Name:", name)
print("Age:", age)

# -----------------------------------------------------------------
# 3. DATATYPES
# -----------------------------------------------------------------
# Common Datatypes in Python:
# - str: String (Text)
# - int: Integer (Whole numbers)
# - float: Floating point (Decimal numbers)
# - bool: Boolean (True or False)

# checking the type of a variable
print(type(name))   # Output: <class 'str'>
print(type(age))    # Output: <class 'int'>
print(type(height)) # Output: <class 'float'>

# -----------------------------------------------------------------
# 4. USER-INPUTS
# -----------------------------------------------------------------
# The input() function always returns data as a STRING.

user_name = input("Enter your name: ")
print("Welcome,", user_name)

# If you want a number, you must convert it (Typecasting - next lesson)
user_age = input("Enter your age: ") 
print("Your age as string:", user_age, "| Type:", type(user_age))

# EXPERT TIP: Multiple assignment
x, y, z = "Orange", "Banana", "Cherry"
print(x, y, z)

# =================================================================
# SUMMARY:
# - Variables store data.
# - type() shows what kind of data it is.
# - input() always gives a string.
# =================================================================
