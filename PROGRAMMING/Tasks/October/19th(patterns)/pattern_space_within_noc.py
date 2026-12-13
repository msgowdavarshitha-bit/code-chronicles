n=int(input("Enter the number: "))

noc=n  #number of stars on LHS
nor=n   #number of stars on RHS
for i in range(1,n+1):
    for j in range(1,n*2):

        if j<=noc or j>=nor:
            print("*",end="")
        else:
            print(" ",end="")
    print()
    noc-=1
    nor+=1

# Enter the number: 4
# *******
# *** ***
# **   **
# *     *

print("New logic without nor")
noc=n
for i in range(n,1-1,-1):
    for j in range(1,n*2):
        if j<=i or j>=noc:
            print("*",end="")
        else:
            print(" ",end="")
    print()
    noc+=1


# Enter the number: 4
# *******
# *** ***
# **   **
# *     *

# NOTE:- both are same but 1st is using nor and noc (incrementing i and j both)
#                          2nd is using noc only along with decrementing i loop