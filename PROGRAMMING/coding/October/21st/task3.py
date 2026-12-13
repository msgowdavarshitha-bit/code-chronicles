n=int(input("Enter the number: "))

for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")

    for j in range(1,i+1):
        print(j, end="")
    print()



# Enter the number: 4
#    1
#   12
#  123
# 1234



#practice and check
for i in range(1,n+1):
    for k in range(n,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print(j,end="")
    print()