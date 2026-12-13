noc=1
n=int(input("Enter a number: "))

for i in range(1,n*2):
    for k in range(n,noc,-1):
        print(" ",end="")
    for j in range(1,noc*2):
        print("*",end="")
    print()
    if i<n:
        noc+=1
    else:
        noc-=1


print("RHS parallelogram")
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,n+1):
        print("*",end="")
    print()

print("LHS parallelogram")
for i in range(1,n+1):
    for k in range(1,i):
        print(" ",end="")
    for j in range(1,n+1):
        print("*",end="")
    print()


print("first half of butterfly")
noc=(n*2)-1
for i in range(1,n+1):
    for j in range(1,n*2):
        if j<=i or j>=noc:
            print("*",end="")
        else:
            print(" ",end="")
    print()
    noc-=1

print("second half of butterfly")
noc=n
for i in range(n,1-1,-1):
    for j in range(1,n*2):
        if j<=i or j>=noc:
            print("*",end="")
        else:
            print(" ",end="")
    print()
    noc+=1