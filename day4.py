"""
4. Count Even and Odd Digits in a Number
Take an integer and count how many even and how many odd digits it has.

Input: 12345 → Output: Even = 2, Odd = 3
"""
n=input("enter any number:")
idx=0
digit=0
while idx<len(n):
    digit=int(n[idx])
    
    if digit%2==0:
        print(digit,"even number")

    else:
        print(digit,"odd number")
    idx+=1
  