print("WAP to swap b/w the alphabetic")


print("1. With minimal object creation")
def swapCase(s):
    res = ""
    for ch in s:
        if "a" <= ch <= "z":
            res += chr(ord(ch) - 32)
        elif "A" <= ch <= "Z":
            res += chr(ord(ch) + 32)
        else:
            res += ch
    return res
s = input("Enter a string: ")
print(swapCase(s))



print("2. with minimum memory usage")
def swapCaseArr(s):
    l1 = list(s)
    for i in range(len(l1)):
        if "a" <= l1[i] <= "z":
            l1[i]= chr(ord(l1[i]) - 32)
        elif "A" <= l1[i] <= "Z":
            l1[i] = chr(ord(l1[i]) + 32)
    return "".join(l1)

st=input("Enter the string: ")
result=swapCaseArr(st)
print("After the conversion: ",result)