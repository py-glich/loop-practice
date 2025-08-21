# Day 8 Python Practice File
# Write your code below
"""
8. Print Sum of Digits at Even and Odd Positions

For a given number, print the sum of digits at even positions and odd positions (from right to left).

Input: 123456 → Even pos sum: 2+4+6 = 12, Odd pos sum: 1+3+5 = 9
"""
n=input("enter any number:")
idx=0
even=0
odd=0

while idx<len(n):
    digit=int(n[idx])
    if digit%2==0:
        even+=digit
    else:
        odd+=digit
    idx+=1
print(even,"even number")
print(odd,"odd number")

    
