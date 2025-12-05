# for i in range(5):
#     for j in range(5):
#         print("*", end="  ")   #square
#     print()

for i in range(1,6):
    for j in range(i):
        print(i, end="  ")   #triangle1
    print()
s=0
for i in range(5,0,-1):
    s=s+1
    for j in range(1,i+1):
        print(s, end="  ")   #triangle2
    print()
for i in range(5,0,-1):
    for j in range(1,i+1):
        print("5", end="  ")   #triangle3
    print()
c=1
for i in range(0,6):
    for j in range(0,i):