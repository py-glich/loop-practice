# Day 5 Python Practice File
# Write your code below
"""
5. Print Digits in Words

Take a number and print its digits in words using a loop.

Input: 204 → Output: Two Zero Four
"""
n=input("enter any number:")
idx=0
digit_words = { '0': "Zero", '1': "One", '2': "Two", '3': "Three", '4': "Four", '5': "Five", '6': "Six", '7': "Seven", '8': "Eight", '9': "Nine" }
while idx<len(n):
    digit=n[idx]
    if digit in digit_words:
        print(digit_words[digit],end=" ")
    idx+=1