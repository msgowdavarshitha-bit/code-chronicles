n=int(input("ENter the number: "))

for i in range(1,n+1):
    for j in range(n,i-1,-1):
        print(i,end="")
    print()


# ENter the number: 4
# 1111
# 222
# 33
# 4



for i in range(n,1-1,-1):
    for j in range(1,i+1):
        print(i,end="")
    print()

# 4444
# 333
# 22
# 1