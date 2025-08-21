# Day 1 Python Practice File
# Write your code below
"""
1. Sum of Digits Until Single Digit
Take an integer and repeatedly add its digits until you get a single digit.

Example: 987 → 9+8+7 = 24 → 2+4 = 6 → Output: 6
"""
n=input("enter any number:")
digit=0
while len(n)>1:
    digit=0
    i=0
    while i<len(n):
        digit+=int(n[i])
        i+=1
        print(digit)
    n=str(digit)
print(n)
