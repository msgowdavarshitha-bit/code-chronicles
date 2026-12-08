def intArr():
    l1=[]
    while True:
        try:
            n=int(input("Enter the element: "))
            l1.append(n)
        except ValueError:      
            return l1

def mergeSortMerging(arr,start,mid,end):
    i,j=start,mid+1
    res=[]
    for k in range(start, end+1):
        if i<=mid and j<=end:
            if arr[i]>arr[j]:
                res.append(arr[i])
                i+=1
            else:
                res.append(arr[j])
                j+=1
        else:
            if i<=mid:
                res.append(arr[i])
                i+=1
            elif j<=end:
                res.append(arr[j])
                j+=1

    for k in range(0,len(res)):
        arr[start]=res[k]
        start+=1

def mergeDivision(arr,start,end):
    if start>=end:
        return
    mid=(start+end)//2
    mergeDivision(arr,start,mid)       
    mergeDivision(arr,mid+1,end)      
    mergeSortMerging(arr,start,mid,end)  
    
arr=intArr()
mergeDivision(arr,0,len(arr)-1)
print("Sorted array:",arr)