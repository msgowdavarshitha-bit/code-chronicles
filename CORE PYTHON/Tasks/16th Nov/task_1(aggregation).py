# Task 1: 
# 
# Aggregation – Department and Teacher 
# 
# Create a class Teacher with the following attributes: 
# ● teacher_name 
# ● subject 
# 
# Create a class Department with the following attributes: 
# ● department_name 
# ● teacher (Teacher object) 
# 


# Requirements: 
# 1. Create a Teacher object independently. 
# 2. Pass the Teacher object to the Department class. 
# 3. Create a method display_department() to display department and teacher details. 
# 4. Demonstrate that the Teacher object can exist independently of the Department object. 

class Teacher:
    def __init__(self,teacher_name,subject ):
        self.teacher_name =teacher_name 
        self.subject =subject

class Department:
    def __init__(self,department_name,teacher):
        self.department_name=department_name
        self.teacher=teacher

    def department(self):
        print("Name of the department: ",self.department_name)
        print("Name of the teacher: ",self.teacher.teacher_name)
        print("SUbject handled by the teacher: ",self.teacher.subject)


n=input("Enter the name of the teacher: ")
s=input("Enter the subject that the teacher handles: ")
d=input("Enter the name of the department: ")
t1=Teacher(n,s)
d1=Department(d,t1)
d1.department()

del d1
#here i deleted the 2nd class and 1st class is independent and doesnt depend on class2, so even though i deleted it(class 1) still exits

print(t1.teacher_name)
print(t1.subject)