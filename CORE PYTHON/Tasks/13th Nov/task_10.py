# Task 10: KGS Software Company – Employee Management System 
# Question: 
# Concept: Inheritance + Constructor + super() + Method Overriding 
# 
# Develop a simple employee management system for Kaizentrix Global Solutions (KGS). 
# Create a parent class Employee with the following 
# attributes: ● name ● employee_id ● salary Methods: ● display_details() ● work() 
# Create three child classes:              
#           Employee           
#           /    |    \     
#    Developer  Tester  HR 
# 
# 1. Developer Class Additional attributes: 
#   ● programming_language 
#   ● project Override the work() method. 
# 
# Expected Output: Arun is developing the Employee Portal using Python 
# 
# 2. Tester Class Additional attribute: 
#   ● testing_tool Override the work() method. 
# Expected Output: None None                                                                                                                                   Priya is testing the Employee Portal using Selenium 3. HR Class Additional attribute: ● department Override the work() method. Expected Output: Meena is managing the HR department Requirements: 1. Implement __init__() in the parent and child classes. 2. Use super() to initialize parent class attributes. 3. Implement parent and child class attributes. 4. Override the work() method in all three child classes. 5. Display employee details. 6. Create objects for Developer, Tester, and HR. 7. Demonstrate how inheritance reduces code duplication. 


class Employee:
    def __init__(self,name,employee_id,salary):
        self.name=name
        self.employee_id=employee_id
        self.salary=salary

    def display_details(self):
        print("Name of the employee: ",self.name)
        print("ID of the employee: ",self.employee_id)
        print("Salary of the employee: ",self.salary)

    def work(self):
        print("Employee is working")



class Developer(Employee):
    def __init__(self,name,employee_id,salary,programming_language,project):
        super().__init__(name,employee_id,salary)
        self.programming_language=programming_language
        self.project=project

    def work(self):
        print(self.name,"is developing the",self.project,"using",self.programming_language)


class Tester(Employee):
    def __init__(self,name,employee_id,salary,testing_tool,project):
        super().__init__(name,employee_id,salary)
        self.testing_tool=testing_tool
        self.project=project

    def work(self):
        print(self.name,"is testing the",self.project,"using",self.testing_tool)


class HR(Employee):
    def __init__(self,name,employee_id,salary,department):
        super().__init__(name,employee_id,salary)
        self.department=department

    def work(self):
        print(self.name,"is managing the",self.department,"department")


d=Developer("Arun",101,50000,"Python","Employee Portal")
t=Tester("Priya",102,40000,"Selenium","Employee Portal")
h=HR("Meena",103,35000,"HR")


print("Developer Details")
d.display_details()
d.work()

print()

print("Tester Details")
t.display_details()
t.work()

print()

print("HR Details")
h.display_details()
h.work()
        