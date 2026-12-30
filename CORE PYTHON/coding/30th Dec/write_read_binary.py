fname=input("Enter the source file name: ")
fptr1=open(fname,'rb')
data=fptr1.read()
print(data)



fname1=input("Enter the destination file name: ")
fptr2=open(fname1,'wb')
fptr2.write(data)




fptr1.close()
fptr2.close()