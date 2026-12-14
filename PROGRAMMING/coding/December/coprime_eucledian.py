def co_prime(n1,n2):

    while n1>0:
        if n1<n2:
            n1,n2=n2,n1

        n1=n1%n2 
        #n2=n2
    return n2==1

n1=int(input("Enter the first number: "))
n2=int(input("Enter the second number: "))
if co_prime(n1,n2):
    print("Its a co-prime")
else:
    print("Its not a co-prime")