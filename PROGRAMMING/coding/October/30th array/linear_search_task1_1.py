#To create user defined array
def intArr():
    lst=[]
    while True:
        try:
            n=int(input("Enter the element: "))
            lst.append(n)
        except Exception as e:
            return lst

#To search the target in the array
def linearSearchIndex(a,target):
    for i in range(0,len(a)):
        if target==a[i]:
            return i
    #return -1 only if it not present in complete array    
    return -1

a=intArr()
target=int(input("Enter the element to be searched: "))
result=linearSearchIndex(a,target)
print(result)
