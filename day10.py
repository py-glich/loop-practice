# Day 10 Python Practice File
# Write your code below
"""
10. Binary to Decimal Conversion (Using Loop)
Take a binary number (e.g., 1101) as input and convert it to decimal using loops.
Input: 1101 → Output: 13
"""
binary = input("Enter a binary number: ")
idx=0
decimal=0
while idx<len(binary):
    digit=int(binary[len(binary)-1-idx])
    decimal+=digit*(2**idx)
    idx+=1
print(decimal)