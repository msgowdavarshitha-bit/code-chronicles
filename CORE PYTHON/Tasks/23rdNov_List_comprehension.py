# 1. Employee Salary Increment  
# You have a list of employee salaries: 
# salaries = [18000, 22000, 25000, 30000, 35000] 
# Task: Give every employee a ₹3,000 increment using list comprehension. 
# Expected output: [21000, 25000, 28000, 33000, 38000] 

salaries=[18000, 22000, 25000, 30000, 35000] 
res1=[i+3000 for i in salaries]
print(res1)


# 2. Even Employee IDs  
# An organization has employee IDs: 
# employee_ids = [101, 102, 103, 104, 105, 106, 107, 108] 
# Task: Create a new list containing only the even employee IDs. 
# Expected output: 
# [102, 104, 106, 108] 
# Concept: List comprehension + if 

employee_ids=[101, 102, 103, 104, 105, 106, 107, 108]
res2=[i for i in employee_ids if i%2==0]
print(res2)



# 3. Student Pass/Fail Status  
# You have student marks: marks = [85, 42, 76, 35, 91, 28, 67] 
# Task: Create a list where: 
# Marks ≥ 40 → "Pass" 
# Marks < 40 → "Fail" 
# Expected output: ['Pass', 'Pass', 'Pass', 'Fail', 'Pass', 'Fail', 'Pass'] 
# Concept: List comprehension + if-else 

marks=[85, 42, 76, 35, 91, 28, 67] 
res3=["pass" if i>=40 else "fail" for i in marks]    #condition of if else first since it is if-else then for 
print(res3)



# 4. Product Price Discount  
# An e-commerce application has these product prices: 
# prices = [1000, 2500, 5000, 7500, 10000] 
# Task: Apply a 10% discount to every product using list comprehension. 
# Expected output: [900.0, 2250.0, 4500.0, 6750.0, 9000.0] 

prices=[1000, 2500, 5000, 7500, 10000] 
res4=[i-(i*10/100) for i in prices]
print(res4)



# 5. Filter High-Salary Employees  
# A company wants to identify employees earning more than ₹30,000. 
# salaries = [18000, 32000, 25000, 45000, 28000, 55000, 30000] 
# Task: Create a list containing salaries greater than ₹30,000. 
# Expected output: [32000, 45000, 55000] 

salaries=[18000, 32000, 25000, 45000, 28000, 55000, 30000] 
res5=[i for i in salaries if i>30000]
print(res5)



# 6. Convert Names to Uppercase  
# An HR system stores employee names: employees = ["arun", "priya", "karthik", "meena", "rahul"] 
# Task: Convert all employee names to uppercase using list comprehension. 
# Expected output: ['ARUN', 'PRIYA', 'KARTHIK', 'MEENA', 'RAHUL'] 
# Concept: List comprehension + string methods 

employees = ["arun", "priya", "karthik", "meena", "rahul"] 
res6=[i.upper() for i in employees]
print(res6)



# 7. Generate Login Usernames  
# A company has employee names: names = ["Arun", "Priya", "Karthik", "Meena"] 
# Task: Generate usernames by converting each name to lowercase and adding @kgs.com. 
# Expected output: ['arun@kgs.com', 'priya@kgs.com', 'karthik@kgs.com', 'meena@kgs.com'] 
# Hint: name.lower() 

names = ["Arun", "Priya", "Karthik", "Meena"]
res7=[i.lower()+"@kgs.com" for i in names]
print(res7)



# 8)  employees = [     ("Arun", 25000),     ("Priya", 45000),     ("Karthik", 28000),     ("Meena", 55000),     ("Rahul", 32000) ]  
# Task: Create a list containing the names of employees whose salary is above ₹30,000.  
# Expected output:  ['Priya', 'Meena', 'Rahul']  

employees = [     ("Arun", 25000),     ("Priya", 45000),     ("Karthik", 28000),     ("Meena", 55000),     ("Rahul", 32000) ]  
res8=[i for i,j in employees if j>30000]  #i-->names and j-->salaries
print(res8)   