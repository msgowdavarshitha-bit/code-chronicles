print("WAP to convert all the lower case to upper case with minimal memory usage")

def upperCaseCOnvert(s):
    l2=list(s)
    #convert it into list
    for i in range(0,len(l2)):
        if "a"<=l2[i]<="z":
            l2[i]=chr(ord(l2[i])-32) 
            #since this is a list dont concatenate just update the original with converted new value
    return "".join(l2)   #once converted everything just join each element of list to for a string   


s=input("Enter the string: ")
result=upperCaseCOnvert(s)
print(result)