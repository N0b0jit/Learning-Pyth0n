# =================================================================
# MODULE 1: PYTHON BASICS - STRING MANIPULATION & PROBLEM SOLVING
# =================================================================
# This file covers:
# 1. String Basics & Casing
# 2. String Length
# 3. Cleaning Text (Stripping)
# 4. Splitting and Joining
# 5. Find and Replace
# 6. Slicing Strings
# 7. Checking Content (Boolean Methods)
# 8. PRACTICE PROBLEMS & SOLUTIONS (Real-world examples)
# =================================================================

# -----------------------------------------------------------------
# 1. STRING BASICS & CASING
# -----------------------------------------------------------------
# Strings are immutable sequences of characters.
text = "  Python is Amazing!  "

print("--- 1. Casing ---")
print("Original:   ", text)
print("Upper:      ", text.upper())       # PYTHON IS AMAZING!
print("Lower:      ", text.lower())       # python is amazing!
print("Capitalize: ", text.strip().capitalize()) # Python is amazing!
print("Title:      ", text.title())       # Python Is Amazing!
print("Swap Case:  ", text.swapcase())    # pYTHON IS aMAZING!

# -----------------------------------------------------------------
# 2. STRING LENGTH
# -----------------------------------------------------------------
# len() is a built-in function, not a string method
print("\n--- 2. Length ---")
print("Length of text:", len(text)) # 22 (includes spaces)

# -----------------------------------------------------------------
# 3. CLEANING TEXT (STRIPPING)
# -----------------------------------------------------------------
# Removing extra whitespace from start/end
raw_data = "   data   "
print("\n--- 3. Cleaning ---")
print(f"Original:      '{raw_data}'")
print(f"Strip (Both):  '{raw_data.strip()}'")   # Removes both sides
print(f"Lstrip (Left): '{raw_data.lstrip()}'")  # Removes left side
print(f"Rstrip (Right):'{raw_data.rstrip()}'")  # Removes right side

# -----------------------------------------------------------------
# 4. SPLITTING AND JOINING
# -----------------------------------------------------------------
# Turning strings into lists and back
sentence = "Apple, Banana, Cherry"
fruits = sentence.split(", ")

print("\n--- 4. Split & Join ---")
print("Split List:   ", fruits) 

new_sentence = " - ".join(fruits)
print("Joined String:", new_sentence) 

# -----------------------------------------------------------------
# 5. FIND AND REPLACE
# -----------------------------------------------------------------
quote = "Python is hard but Python is powerful"
print("\n--- 5. Find & Replace ---")
print("Count 'Python':", quote.count("Python")) 
print("Index of 'hard':", quote.find("hard"))   
print("Replaced:      ", quote.replace("hard", "easy"))

# -----------------------------------------------------------------
# 6. SLICING STRINGS
# -----------------------------------------------------------------
# Syntax: [start : end : step]
lang = "Python Programming"
print("\n--- 6. Slicing ---")
print(f"Original: '{lang}'")

# Basic Ranges
print("First 6 [0:6]:", lang[0:6])   
print("Middle [7:18]:", lang[7:18])  

# Omitted Arguments (Shortcuts)
print("Start to 6 [:6]:", lang[:6])    
print("7 to End [7:]:  ", lang[7:])    

# Using Steps
print("Every 2nd [::2]:", lang[::2])  

# Negative Indexing (From the end)
print("Last char [-1]: ", lang[-1])    
print("Last 3 [-3:]:  ", lang[-3:])   
print("Reverse [::-1]:", lang[::-1])  

# -----------------------------------------------------------------
# 7. CHECKING CONTENT (BOOLEAN METHODS)
# -----------------------------------------------------------------
check = "Python3"
num = "123456"

print("\n--- 7. Checks ---")
print(f"'{check}' is Alnum?", check.isalnum()) # Letters + Numbers
print(f"'{check}' is Alpha?", check.isalpha()) # Letters only
print(f"'{num}' is Digit?", num.isdigit())   # Numbers only
print(f"Start 'Py'?", check.startswith("Py")) 
print(f"End '3'?", check.endswith("3"))       

# =================================================================
# SUMMARY:
# - Strings are Immutable (cannot be changed in place).
# - Use .strip(), .split(), and .join() for data cleaning.
# - Slicing [::-1] is the quick way to reverse a string.
# - Content checks (.isalnum, .isdigit) are crucial for validation.
# =================================================================
