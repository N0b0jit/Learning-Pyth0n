# =================================================================
# MODULE 1: PYTHON BASICS - CONDITIONAL STATEMENTS
# =================================================================
# This file covers:
# 1. If / Else / Elif
# 2. Logical Operators in Conditions
# 3. Nested If Statements
# 4. Short Hand If (Ternary)
# =================================================================

# -----------------------------------------------------------------
# 1. IF / ELIF / ELSE
# -----------------------------------------------------------------
# Python uses indentation (spaces) to define blocks of code.

marks = 85

if marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
else:
    print("Need to work harder!")

# -----------------------------------------------------------------
# 2. LOGICAL OPERATORS IN CONDITIONS
# -----------------------------------------------------------------
age = 20
has_license = True

if age >= 18 and has_license:
    print("You can drive.")
else:
    print("You cannot drive.")

# -----------------------------------------------------------------
# 3. NESTED IF STATEMENTS (If inside an If)
# -----------------------------------------------------------------
num = 15

if num >= 0:
    if num == 0:
        print("Number is Zero")
    else:
        print("Number is Positive")
else:
    print("Number is Negative")

# -----------------------------------------------------------------
# 4. SHORT HAND / TERNARY OPERATOR
# -----------------------------------------------------------------
# [on_true] if [condition] else [on_false]
a = 10
b = 20
result = "a is greater" if a > b else "b is greater or equal"
print(result)

# SIMPLE SHORT HAND IF (for single line)
if a < b: print("a is smaller than b")

# -----------------------------------------------------------------
# PROBLEM SOLVING - CHECK VOWEL
# -----------------------------------------------------------------
# char = input("Enter a letter: ").lower()
# if char in "aeiou":
#     print("It's a Vowel")
# else:
#     print("It's a Consonant")

# EXPERT TIP: Use '.lower()' on string inputs to handle both 'A' and 'a'.

# =================================================================
# SUMMARY:
# - Indentation is CRITICAL in Python.
# - elif is short for 'else if'.
# - Use logical operators to combine multiple conditions.
# =================================================================
