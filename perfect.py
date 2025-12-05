x = int(input("enter a number"))
n = 0
for i in range(1,(x//2)+1):
    if x% i == 0:
        n=n+i
if n == x:
    print("perfect number")
else:
    print("not perfect number")