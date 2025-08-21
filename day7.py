# Day 7 Python Practice File
# Write your code below
"""
7. Count Frequency of a Digit

Take a number and a digit, then count how many times that digit occurs in the number.

Input: number = 552235, digit = 5 → Output: 3
"""
n=input("enter any number:")
idx=0
freq={}
while idx<len(n):
    digit=n[idx]
    if digit not in freq:
        freq[digit]=0
    freq[digit]+=1
    print(freq)
    idx+=1
