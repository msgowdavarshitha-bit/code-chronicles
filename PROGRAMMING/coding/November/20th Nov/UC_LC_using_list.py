print("To convert only the upper case alphabets to lower case with minimal usage of memory")

def UC_LC(s):
    l1=list(s)
    for i in range(0,len(l1)):
        if 'A'<=l1[i]<='Z':
            l1[i]=chr(ord(l1[i])+32)
    return "".join(l1)


s=input("Enter the string: ")
result=UC_LC(s)
print(result)