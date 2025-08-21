# Day 2 Python Practice File
# Write your code below
"""
2. Find the Largest Digit in a Number
Take an integer from the user and print the largest digit in that number.

Input: 53921 → Output: 9
"""
n = input("Enter any number:")  # ✅ OK, input is string
idx = 0  # ✅ index starts at 0

Digit = 0

while idx < len(n):  # ❌ Problem 2: You are looping until "first digit's value" instead of "length of n".
    num_count = (n[idx])  # ❌ Problem 1: This only takes the FIRST digit (e.g., 5), not the total number of digits.
    #Digit += num_count  # ❌ Problem 3: You are adding the same value again and again, instead of comparing digits.
    if Digit < int(num_count):  # ❌ Problem 4: This condition is for finding the smallest, not largest digit.
        Digit = int(num_count)  # ❌ Problem 5: This sets largest to the same number every time.
        #print(Digit)  # ⚠ Will print inside the loop unnecessarily
    idx += 1

print(Digit)  # ✅ Prints at the end
"""

n = input("Enter any number:")
idx = 0
Digit = 0

while idx < len(n):  # loop through all digits
    if int(n[idx]) > Digit:  # if current digit is bigger than largest so far
        Digit = int(n[idx])  # update largest
    idx += 1

print(Digit)
"""