def isPrime(n):
    if n<2:
        return False

    count=0
    i=1
    while i*i<=n:
        if n%i==0:
            count+=1
            if i!=(n//i):
                count+=1
        i+=1
    return count==2

n=int(input("Enter the number of prime numbers you need: "))
series=2
while n>0:
    if isPrime(series):
        print(series,end=" ")
        n-=1
    series+=1