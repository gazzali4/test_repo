# x = input("enter a string\n")
# print(x.swapcase())
x = input("enter a string\n")
k=""
for i in x:
    if i.islower():
      k=k+i.upper()
    else:
        k=k+i.lower()
print(k)