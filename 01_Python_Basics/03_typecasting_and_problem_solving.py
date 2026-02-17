# =================================================================
# MODULE 1: PYTHON BASICS - TYPECASTING, SUBTYPES & PROBLEM SOLVING
# =================================================================
# This file covers:
# 1. TypeCasting (Manual Conversion)
# 2. Subtypes / Built-in Methods
# 3. Problem solving (Real-world examples)
# =================================================================

# -----------------------------------------------------------------
# 1. TYPECASTING
# -----------------------------------------------------------------
# Converting one datatype to another.

# String to Integer
a = "123"
b = int(a) 
print(b + 7) # 130 (Works because 'a' is now an int)

# Integer/Float to String
score = 95
message = "My score is " + str(score)
print(message)

# String to Float
pi_str = "3.14"
pi_float = float(pi_str)
print(pi_float * 2)

# -----------------------------------------------------------------
# 2. SUBTYPES / STRING METHODS (Important for Data Analytics)
# -----------------------------------------------------------------
text = "  python for data analytics  "

print(text.upper())      # ALL CAPS
print(text.title())      # First Letter Capital
print(text.strip())      # Removes leading/trailing spaces
print(text.replace("python", "Java")) # Replaces words

# EXPERT TIP: You can do typecasting directly on input()
# value = int(input("Number: ")) 

# =================================================================
# SUMMARY:
# - int(), float(), str() are main typecasting functions.
# - Always convert input() if you need to do math.
# =================================================================
