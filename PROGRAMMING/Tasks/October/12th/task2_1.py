print("TO display below series by getting user defined n")
#if n=4
#1 2 3 4 4 3 2 1
#No change in base condition, no change recursive function call
#need 3rd variable  accepted



def func1(n,start):
    if start>n:
        return
    print(start,end=" ")
    func1(n,start+1)
    print(start,end=" ")


n=int(input('Enter the number: '))
func1(n,1)