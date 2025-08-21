# Day 6 Python Practice File
# Write your code below
"""
6. Palindrome Number Checker

Check if a number is a palindrome using a loop.

A number that reads the same forward and backward.
Example: 121 → Palindrome | 123 → Not Palindrome

n=input("enter any number:")

lenght=len(n)-1
idx=lenght
dig=" "
while lenght>=0:
    dig+=n[idx]
    if dig ==n:
        print("It's a palindrome:", n)
    else:
        print("It's not a palindrome:", n)
    idx-=1
❌ Issues

while lenght >= 0: → You never update lenght, so the loop condition doesn’t work as expected.
(You should use idx for the countdown instead of lenght.)

You are comparing inside the loop — that means you’re checking after each digit, not after the full reverse is built.
"""
n=input("enter any number:")
lenght=len(n)-1
dig=""
while lenght>=0:
    dig+=n[lenght]
    lenght-=1
if n==dig:
    print("It's a palindrome:", n)

else:
    print("It's not a palindrome:", n)
    

