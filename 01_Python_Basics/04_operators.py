# =================================================================
# MODULE 1: PYTHON BASICS - OPERATORS AND OPERANDS
# =================================================================
# This file covers:
# 1. Arithmetic Operators
# 2. Comparison Operators
# 3. Logical Operators
# 4. Identity & Membership Operators
# =================================================================

# -----------------------------------------------------------------
# 1. ARITHMETIC OPERATORS
# -----------------------------------------------------------------
x = 10
y = 3

print("Addition:", x + y)       # 13
print("Subtraction:", x - y)    # 7
print("Multiplication:", x * y) # 30
print("Division:", x / y)       # 3.333...
print("Floor Division:", x // y)# 3 (Removes decimal)
print("Modulus:", x % y)        # 1 (Remainder)
print("Exponentiation:", x ** y)# 10^3 = 1000

# -----------------------------------------------------------------
# 2. COMPARISON OPERATORS (Returns True or False)
# -----------------------------------------------------------------
a = 5
b = 8

print(a == b)  # Equal to (False)
print(a != b)  # Not equal to (True)
print(a > b)   # Greater than (False)
print(a <= b)  # Less than or equal to (True)

# -----------------------------------------------------------------
# 3. LOGICAL OPERATORS
# -----------------------------------------------------------------
x = 7
print(x > 5 and x < 10) # True (Both must be true)
print(x > 10 or x < 8)  # True (At least one must be true)
print(not(x > 5))       # False (Reverses the result)

# -----------------------------------------------------------------
# 4. IDENTITY & MEMBERSHIP OPERATORS
# -----------------------------------------------------------------

# Identity (is, is not) - checks if they are the SAME OBJECT in memory
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(list1 is list2)     # False (Same content, different objects)
print(list1 is list3)     # True (Pointing to same object)
print(list1 == list2)    # True (Checking value equality)

# Membership (in, not in) - checks if value exists in a sequence
fruit = "Apple"
print("p" in fruit)      # True
print("z" not in fruit)  # True

# EXPERT TIP: Use // for integer division and % to check odd/even numbers.
# even_check = 10 % 2 == 0 # Result is True

# =================================================================
# SUMMARY:
# - Arithmetic: Math (+, -, *, /, //, %, **)
# - Comparison: Check values (==, !=, >, <)
# - Logical: Combine conditions (and, or, not)
# - Membership: Check presence (in)
# =================================================================
