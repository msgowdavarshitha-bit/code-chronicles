n=int(input("Enter the number: "))
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i*2):
        print("*",end="")
    print()

print()

for i in range(n,1-1,-1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i*2):
        print("*",end="")
    print()