def countDigits(n,count):
    if n<=0:
        return count 
    return countDigits(n//10,count+1)

def isArmstrong(n,power,asn,temp):
    if n<=0:
        return temp==asn

    base=n%10
    return isArmstrong(n//10,power,asn+(base**power),temp)

n=int(input("Enter the number: "))
power=countDigits(n,0)
if isArmstrong(n,power,0,n):
     print("It is a armstrong number")
else:
    print("It is not an armstrong number")