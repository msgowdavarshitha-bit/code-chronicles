import pickle

class Employee:
    def __init__(self,name,age,email,place,role):
        self.name=name
        self.age=age
        self.email=email
        self.place=place
        self.role=role

    def emp_details(self):
        print(self.name,"\n",self.age,"\n",self.email,"\n",self.place,"\n",self.role)

e=Employee("varshitha",22,"varsa@gmail.com","Hassan","Deveopler")
e.emp_details()

f=open("CORE PYTHON\\coding\\data.txt",'wb')  
#must use wb instead of w because pickle stores Python objects in binary format, not as normal text.
pickle.dump(e,f)
f.close()
print("DONE")

