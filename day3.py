# Day 3 Python Practice File
# Write your code below
"""
3. Print Number Pattern (Right-Aligned Triangle)
Print the following pattern for n = 5:
        1
      1 2
    1 2 3
  1 2 3 4
1 2 3 4 5
"""
n=5
i=1
while n>0:
    space=" "*n
    star="".join(str(j) for j in range(1, i + 1))
    print(space+star)
    n-=1
    i+=1

k=5
y=1
for j in range(k,0,-1):
    space1=" "*j
    star1="".join(str(x) for x in range(1, y + 1))
    print(space1+star1)
    k-=1
    y+=1


