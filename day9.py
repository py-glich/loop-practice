# Day 9 Python Practice File
# Write your code below
"""
9. Find First and Last Digit of a Number

Take a number and print its first digit and last digit using loops.
"""
n=input("enter any number:")
idx=0
digit=0
print(int(n[idx]))
while idx<len(n):
    digit=n[idx]
    idx+=1

print(digit)
#next question
n = input("Enter any number: ")
idx = 0
first_digit = None
last_digit = None

while idx < len(n):
    digit = int(n[idx])
    if idx == 0:              # first time in loop → first digit
        first_digit = digit
    last_digit = digit        # keeps updating → ends as last digit
    idx += 1

print("First digit:", first_digit)
print("Last digit:", last_digit)
