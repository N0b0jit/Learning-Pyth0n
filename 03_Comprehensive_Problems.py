# =================================================================
# MODULE 3: COMPREHENSIVE PROBLEM SOLVING GUIDE
# =================================================================
# This file is a collection of all practice problems from the course.
# Topics Covered:
# 1. Basic Math & Input (Typecasting)
# 2. Conditional Logic (If/Else)
# 3. Loops (For/While)
# 4. String Manipulation
# 5. Real-World Scenarios
# =================================================================

# =================================================================
# SECTION 1: BASICS (MATH & INPUTS)
# =================================================================

# --- PROBLEM 1: Age Calculator ---
# Topic: Typecasting (String -> Int)
# Beginner Logic: Input typically comes as text. We must convert it to number to subtract.
def calculate_age():
    print("\n--- [Prob 1] Age Calculator ---")
    current_year = 2025
    birth_year = input("Enter your birth year: ")
    # Converting string input to integer
    age = current_year - int(birth_year)
    print("You are", age, "years old.")

# --- PROBLEM 2: Simple Addition ---
# Topic: Input handling & Float conversion
def add_two_numbers():
    print("\n--- [Prob 2] Add Two Numbers ---")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print(f"Sum: {num1 + num2}")

# --- PROBLEM 3: Area Calculator (Menu Driven) ---
# Topic: Conditionals & Math
def area_calculator():
    print("\n--- [Prob 3] Area Calculator ---")
    print("1. Square (side * side)")
    print("2. Rectangle (length * width)")
    print("3. Circle (3.14 * r^2)")
    choice = input("Choose shape (1-3): ")
    
    if choice == '1':
        side = float(input("Side: "))
        print(f"Area: {side * side}")
    elif choice == '2':
        l = float(input("Length: "))
        w = float(input("Width: "))
        print(f"Area: {l * w}")
    elif choice == '3':
        r = float(input("Radius: "))
        print(f"Area: {3.1416 * r * r}")
    else:
        print("Invalid Choice")

# =================================================================
# SECTION 2: LOGIC & LOOPS
# =================================================================

# --- PROBLEM 4: Odd or Even? ---
# Topic: Modulus Operator (%)
# Logic: If a number divides by 2 with remainder 0, it's Even.
def check_odd_even(num):
    print(f"\n--- [Prob 4] Check Odd/Even ({num}) ---")
    if num % 2 == 0:
        print(f"{num} is Even")
    else:
        print(f"{num} is Odd")

# --- PROBLEM 5: Check Prime Number ---
# Topic: Loops & Math
# Logic: A prime number has only 2 factors: 1 and itself.
def check_prime(n):
    print(f"\n--- [Prob 5] Check Prime ({n}) ---")
    if n <= 1:
        print("False (Not Prime)")
        return
    
    is_prime = True
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
            
    print(f"Is {n} Prime? {is_prime}")

# --- PROBLEM 6: Sum of Even Numbers (1-50) ---
# Topic: Loops & Conditions
def sum_even_numbers():
    print("\n--- [Prob 6] Sum of Evens (1-50) ---")
    total = 0
    for i in range(1, 51):
        if i % 2 == 0:
            total += i
    print(f"Total Sum: {total}")

# --- PROBLEM 7: Fibonacci Series ---
# Topic: Loop Logic
# Logic: Next number = Sum of previous two (0, 1, 1, 2, 3, 5...)
def fibonacci_series(n):
    print(f"\n--- [Prob 7] Fibonacci Series ({n} nums) ---")
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(str(a))
        a, b = b, a + b
    print(", ".join(result))

# --- PROBLEM 8: Number Pattern ---
# Topic: Nested Loops
# Output:
# 1
# 1 2
# 1 2 3
def print_pattern():
    print("\n--- [Prob 8] Number Pattern ---")
    rows = 5
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print() # New line

# =================================================================
# SECTION 3: STRING MANIPULATION
# =================================================================

# --- PROBLEM 9: Palindrome Check (String & Int) ---
# Topic: Slicing [::-1]
def check_palindrome():
    print("\n--- [Prob 9] Palindrome Check ---")
    # String
    word = "madam"
    print(f"Is '{word}' palindrome? {word == word[::-1]}")
    
    # Integer (Convert to str first)
    num = 121
    print(f"Is {num} palindrome? {str(num) == str(num)[::-1]}")

# --- PROBLEM 10: Reverse a String ---
# Topic: Slicing
def reverse_string(text):
    print(f"\n--- [Prob 10] Reverse '{text}' ---")
    print(f"Result: {text[::-1]}")

# --- PROBLEM 11: Data Cleaning (Remove Dots/Chars) ---
# Topic: .replace()
def clean_data():
    print("\n--- [Prob 11] Data Cleaning ---")
    # Removing Dots
    text = "F.R.I.E.N.D.S."
    print(f"Original: {text}")
    print(f"Cleaned:  {text.replace('.', '')}")
    
    # Replace Char
    text2 = "Hello World"
    print(f"Remove 'l' from '{text2}': {text2.replace('l', '')}")

# --- PROBLEM 12: Counting Characters ---
# Topic: .count()
def count_chars():
    print("\n--- [Prob 12] Character Count ---")
    text = "banana"
    print(f"Occurrences of 'a' in '{text}': {text.count('a')}")

# --- PROBLEM 13: Vowel Counter ---
# Topic: Loops & Membership (in)
def count_vowels(text):
    print(f"\n--- [Prob 13] Count Vowels in '{text}' ---")
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    print(f"Total Vowels: {count}")

# --- PROBLEM 14: Sort String Alphabetically ---
# Topic: sorted() function
def sort_string(text):
    print(f"\n--- [Prob 14] Sort String '{text}' ---")
    # sorted() returns a list, so we MUST join it back
    sorted_list = sorted(text)
    print(f"Result: {''.join(sorted_list)}")

# =================================================================
# SECTION 4: REAL WORLD SCENARIOS
# =================================================================

# --- PROBLEM 15: Supermarket Billing System ---
# Topic: Complex Logic (Input + Loop + Math + Conditional)
def billing_system():
    print("\n--- [Prob 15] Billing System (Sample Run) ---")
    # Hardcoded for demo purposes (usually would be input)
    print("(Simulating User Input: 2 Items, Price 500 & 600)")
    total = 500 * 1 + 600 * 1
    
    print(f"Subtotal: {total}")
    if total > 1000:
        discount = total * 0.05
        total -= discount
        print(f"Discount (5%): -{discount}")
    print(f"Final Bill: {total}")

# =================================================================
# MAIN EXECUTION (Uncomment lines to test specific functions)
# =================================================================
if __name__ == "__main__":
    # BASICS
    # calculate_age()
    # add_two_numbers()
    area_calculator() # Running one demo
    
    # LOGIC
    check_odd_even(7)
    check_prime(29)
    sum_even_numbers()
    fibonacci_series(10)
    print_pattern()
    
    # STRINGS
    check_palindrome()
    reverse_string("Data Analytics")
    clean_data()
    count_chars()
    count_vowels("Education")
    sort_string("python")
    
    # REAL WORLD
    billing_system()

# =================================================================
# EXPERT NOTE / SUMMARY:
# - Problem solving is about breaking big tasks into small steps.
# - Always check edge cases (what if input is 0? what if it's negative?).
# - Use readable variable names (e.g., 'total_sum' instead of 'x').
# =================================================================
