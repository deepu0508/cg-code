import time

# Test 1: Without color coding (Plain Text)
print("Test 1 (No Color): Find word DANGER from below list? (Position 1-4)")
print("1. SAFE  2. NORMAL   3. DANGER   4. CLEAR")
t1 = time.time()
ans1 = input("Enter position: ")
time1 = time.time() - t1

# Test 2: With Color coding
print("Test 2 (With Color): Find Red Word Position btw 1-4?")
print("1. SAFE  2. \033[91mDANGER\033[0m    3. NORMAL   4.  CLEAR")
t2 = time.time()
ans2 = input("Enter position: ")
time2 = time.time() - t2

# Result Comparision
print("Result")
print(f"Without Color    -> Correct: {ans1 == "3"}, Time: {time1:.2f} sec")
print(f"With Color       -> Correct: {ans2 == "2"}, Time: {time2:.2f} sec")