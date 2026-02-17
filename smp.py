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
# 8. PRACTICE PROBLEMS & SOLUTIONS
# =================================================================
print("\n" + "="*40)
print("  PRACTICE PROBLEMS SOLUTIONS")
print("="*40)

# --- PROBLEM 1: Fibonacci Series (up to 10 numbers) ---
# Logic: Each number is the sum of the two preceding ones (0, 1, 1, 2, 3...)
print("\n[Prob 1] Fibonacci Series (10 nums):")
a, b = 0, 1
fib_series = []
for _ in range(10):
    fib_series.append(str(a)) # Store as string for easy printing
    a, b = b, a + b
print(", ".join(fib_series))

# --- PROBLEM 2: Check Prime Number ---
# Logic: Prime numbers are only divisible by 1 and themselves.
def check_prime(n):
    if n <= 1: return False
    for i in range(2, int(n**0.5) + 1): # Check up to square root
        if n % i == 0:
            return False
    return True

print("\n[Prob 2] Is 29 Prime?", check_prime(29))
print("         Is 10 Prime?", check_prime(10))

# --- PROBLEM 3: Integer Palindrome ---
# Logic: Convert to string, reverse it, checking if equal.
num_check = 121
is_palindrome = str(num_check) == str(num_check)[::-1]
print(f"\n[Prob 3] Is {num_check} a Palindrome? {is_palindrome}")

# --- PROBLEM 4: Area Calculator ---
# Logic: Simple multiplication.
length, width = 5, 10
print(f"\n[Prob 4] Area of {length}x{width} Rectangle: {length * width}")

# --- PROBLEM 5: Separate String by Comma ---
# A="OOTD.YOLO.ASAP.BRB.GTG.OTW" -> comma separated
A = "OOTD.YOLO.ASAP.BRB.GTG.OTW"
print(f"\n[Prob 5] Replace dots with commas:\nOriginal: {A}\nResult:   {A.replace('.', ',')}")

# --- PROBLEM 6: Sort String Alphabetically ---
# Logic: sorted() returns a list, join() puts it back to string.
unsorted_str = "python"
sorted_str = "".join(sorted(unsorted_str))
print(f"\n[Prob 6] Sort 'python': {sorted_str}")

# --- PROBLEM 7: Remove specific character ---
# Logic: replace() with empty string
target_str = "Hello World"
char_to_remove = "l"
print(f"\n[Prob 7] Remove '{char_to_remove}' from '{target_str}':\nResult:   {target_str.replace(char_to_remove, '')}")

# --- PROBLEM 8: Remove dots from "F.R.I.E.N.D.S." ---
Z = "F.R.I.E.N.D.S."
print(f"\n[Prob 8] Remove dots from '{Z}':\nResult:   {Z.replace('.', '')}")

# --- PROBLEM 9: Count occurrence of specific character ---
search_str = "banana"
char_count = search_str.count("a")
print(f"\n[Prob 9] Count 'a' in '{search_str}': {char_count}")

# --- PROBLEM 10: Reverse User Input String ---
# Logic: Simple [::-1] slicing
sample_input = "Data Analytics"
print(f"\n[Prob 10] Reverse '{sample_input}':\nResult:   {sample_input[::-1]}")

# --- PROBLEM 11: String Palindrome Check ---
word = "madam"
print(f"\n[Prob 11] Is '{word}' a palindrome? {word == word[::-1]}")

# --- PROBLEM 12: Count Vowels ---
vowel_text = "Education"
vowels = "aeiouAEIOU"
count = sum(1 for char in vowel_text if char in vowels)
print(f"\n[Prob 12] Vowels in '{vowel_text}': {count}")

# --- PROBLEM 13: Check Title Case (Capital letter start) ---
# Logic: .istitle() checks this automatically
title_text = "Python Is Cool"
print(f"\n[Prob 13] Is '{title_text}' Title Case? {title_text.istitle()}")

# --- PROBLEM 14: Check Digits Only ---
# Logic: .isdigit()
digit_text = "12345"
print(f"\n[Prob 14] Does '{digit_text}' contain only digits? {digit_text.isdigit()}")

# =================================================================
# SUMMARY (EXPERT NOTE):
# - .replace() is your best friend for cleaning data.
# - Slicing [::-1] is the standard way to reverse anything in Python.
# - Always check data types (.isdigit()) before doing math on inputs.
# =================================================================
