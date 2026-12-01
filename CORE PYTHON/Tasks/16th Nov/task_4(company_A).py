class Employee:
    def __init__(self,employee_name,employee_id,designation):
        self.employee_name=employee_name
        self.employee_id=employee_id
        self.designation=designation

class Company:
    def __init__(self,company_name,employee):
        self.company_name=company_name
        self.employee=employee

    def display_company(self):
        print("===========COMPANY AND EMPLOYEE INFORMATION===========")
        print("Company Name: ",self.company_name)
        print("Employee Name: ",self.employee.employee_name)
        print("Employee ID: ",self.employee.employee_id)
        print("Designation: ",self.employee.designation)


e_n=input("Enter employee name: ")
e_i=int(input("Enter employee ID: "))
d=input("Enter designation: ")
c_n=input("Enter company name: ")

e1=Employee(e_n,e_i,d)
c1=Company(c_n,e1)

c1.display_company()
del c1


print("Employee Name: ",e1.employee.employee_name)
print("Employee ID: ",e1.employee.employee_id)
print("Designation: ",e1.employee.designation)