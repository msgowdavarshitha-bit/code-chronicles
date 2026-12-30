print("FILE HANDLING")


print("2. READ OPERATORS")
print("1.read()")
print("2. tell()")
print("3. seek(bytes)")
print("4.readline()")
print("5.readlines()")


print()
print("1.read()")

fname=input("Enter the file name: ")
fptr=open(fname,"r")
r=fptr.read()
print(r)




print("\n2. tell()")
print(fptr.tell())



print("\n3. seek(bytes)")
f1=fptr.seek(10)
print(f1)


print("\n4.readline()")
fptr=open(fname,"r")
print(fptr.readline())




print("\n5.readlines()")
print(fptr.readlines())


#here every time the fptr which opening of file need to be mentioned BCZ file has to be closed onc eit is created if not closed it will not be properly used by next operation