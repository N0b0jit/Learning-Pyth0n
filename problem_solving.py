# =================================================================
# PYTHON PRACTICE PROBLEMS - MODULE 1 & 2
# =================================================================
# These are the problems found in your original files, 
# rewritten with clean solutions and explanations.
# =================================================================

# -----------------------------------------------------------------
# PROBLEM 1: Odd/Even Check
# -----------------------------------------------------------------
def check_odd_even(num):
    if num % 2 == 0:
        return f"{num} is Even"
    else:
        return f"{num} is Odd"

# -----------------------------------------------------------------
# PROBLEM 2: Sum of first N even numbers
# -----------------------------------------------------------------
# Task: Find sum of all even numbers up to 50.
total_sum = 0
for i in range(1, 51):
    if i % 2 == 0:
        total_sum += i
print("Sum of even numbers (1-50):", total_sum)

# -----------------------------------------------------------------
# PROBLEM 3: Area Calculator
# -----------------------------------------------------------------
def area_calculator():
    print("\n--- Area Calculator ---")
    print("1. Square\n2. Rectangle\n3. Circle\n4. Triangle")
    choice = input("Enter choice (1-4): ")
    
    if choice == '1':
        side = float(input("Side: "))
        print("Area:", side * side)
    elif choice == '2':
        l = float(input("Length: "))
        w = float(input("Width: "))
        print("Area:", l * w)
    elif choice == '3':
        r = float(input("Radius: "))
        print("Area:", 3.1416 * r * r)
    elif choice == '4':
        b = float(input("Base: "))
        h = float(input("Height: "))
        print("Area:", 0.5 * b * h)
    else:
        print("Invalid Choice")

# -----------------------------------------------------------------
# PROBLEM 4: Multi-digit Check
# -----------------------------------------------------------------
# Check if a number is 1-digit, 2-digit, etc. up to 5 digits.
def check_digits(n):
    n = abs(n) # Handle negative numbers
    length = len(str(n))
    if length <= 5:
        print(f"The number has {length} digit(s).")
    else:
        print("Number is larger than 5 digits.")

# -----------------------------------------------------------------
# PROBLEM 5: Pattern Solver
# -----------------------------------------------------------------
# Output:
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5
print("\n--- Pattern ---")
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# -----------------------------------------------------------------
# PROBLEM 6: Billing System (Advanced Scenario)
# -----------------------------------------------------------------
"""
A simple supermarket billing simulation.
1. Take item price and quantity.
2. Apply 5% discount if total > 1000.
"""
def super_market_bill():
    items = int(input("How many items? "))
    total = 0
    for i in range(items):
        price = float(input(f"Price of item {i+1}: "))
        qty = int(input(f"Quantity of item {i+1}: "))
        total += (price * qty)
    
    print("Subtotal:", total)
    if total > 1000:
        discount = total * 0.05
        total -= discount
        print(f"Applied 5% discount: -{discount}")
    
    print("Final Bill:", total)

# Uncomment below to run specific problems
# area_calculator()
# super_market_bill()
