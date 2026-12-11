def intCount(n):
    count=0
    while n>0:
        n=n//10
        count+=1
    return count

def isAsn(n):
    temp=n
    asn=0
    if n<0:
        n*=-1
    pow=intCount(n)
    while n>0:
        digit=n%10
        asn=asn+(digit**pow)
        n=n//10
    if temp<0:
        asn*=-1
    return temp==asn

n=int(input("Enter the number of asn and non asn needed: "))
temp1=n
series=1

print("ASN")
while n>0:
    if isAsn(series):
        print(series,end=" ")
        n-=1
    series+=1

print("\nNon_asn")
series1=1
while temp1>0:
    if not isAsn(series1):
        print(series1,end=" ")
        temp1-=1
    series1+=1