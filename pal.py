x = int(input("enter a number "))
n=x
r = 0
while x != 0:
    l= x % 10
    r = r * 10 + l
    x = x // 10
if r == n:
    print("is palindrome")
else:
    print("is not palindrome")