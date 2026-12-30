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


f=open("CORE PYTHON\\coding\\data.txt",'rb')  
#must use wb instead of w because pickle stores Python objects in binary format, not as normal text.
e=pickle.load(f)
e.emp_details()
f.close()
print("DONE")

#NOTE:-
#pickle.dump() serializes an object, whereas pickle.load() deserializes the object.
# The restored object can be used just like the original object, provided its class definition is available.