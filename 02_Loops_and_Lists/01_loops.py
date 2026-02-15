# =================================================================
# MODULE 2: PYTHON - LOOPS
# =================================================================
# This file covers:
# 1. For Loop
# 2. While Loop
# 3. Nested Loops
# 4. Break and Continue
# 5. Loops with Conditionals
# =================================================================

# -----------------------------------------------------------------
# 1. FOR LOOP (Iterating over a sequence)
# -----------------------------------------------------------------
print("--- For Loop (0 to 4) ---")
for i in range(5):
    print(i)

# range(start, stop, step)
print("\n--- For Loop (2 to 10 with step 2) ---")
for i in range(2, 11, 2):
    print(i)

# -----------------------------------------------------------------
# 2. WHILE LOOP (Runs as long as condition is true)
# -----------------------------------------------------------------
print("\n--- While Loop ---")
count = 1
while count <= 5:
    print("Count is:", count)
    count += 1  # Important: Increment to avoid infinite loop

# -----------------------------------------------------------------
# 3. NESTED LOOPS
# -----------------------------------------------------------------
print("\n--- Nested Loop (Matrix style) ---")
for i in range(1, 4):     # Outer loop
    for j in range(1, 4): # Inner loop
        print(f"({i},{j})", end=" ")
    print() # New line after each inner loop finish

# -----------------------------------------------------------------
# 4. BREAK AND CONTINUE
# -----------------------------------------------------------------

# BREAK: Stops the loop completely
print("\n--- Break Example (stop at 3) ---")
for i in range(1, 10):
    if i == 3:
        break
    print(i)

# CONTINUE: Skips the current iteration and goes to next
print("\n--- Continue Example (skip 3) ---")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# -----------------------------------------------------------------
# 5. LOOPS WITH CONDITIONALS (Problem Solving)
# -----------------------------------------------------------------
print("\n--- Even numbers up to 10 ---")
for i in range(1, 11):
    if i % 2 == 0:
        print(i, "is even")

# EXPERT TIP: You can use an 'else' block with loops! 
# It runs when the loop finishes normally (no break).
# for x in range(3):
#     print(x)
# else:
#     print("Loop Finished!")

# =================================================================
# SUMMARY:
# - for loops are best when you know the number of iterations.
# - while loops are best when waiting for a condition.
# - break exits loop, continue skips one step.
# =================================================================
