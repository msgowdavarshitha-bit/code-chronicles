print("WAP to convert all the lower case to upper case with minimal object creation")
def Upper_case_lower_case(n):
    res=""
    for i in range(0,len(n)):
        if 'A'<=n[i]<='Z':
            res=res+chr(ord(n[i])+32)
        else:
            res=res+n[i]
    return res


n=input("Enter the string: ")
result=Upper_case_lower_case(n)
print("The converted upper case string is: ",result)