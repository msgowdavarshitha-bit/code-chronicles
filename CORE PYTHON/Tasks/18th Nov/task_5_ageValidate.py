# Task 5: 
# 
# Custom Exception – Age Validation 
# 
# Scenario: Create an employee registration system. 
# Requirements: 
# 1. Create a custom exception called InvalidAgeError. 
# 2. Get employee name and age. 
# 3. Employee age must be between 18 and 60. 
# 4. Raise InvalidAgeError if the age is invalid. 
# 5. Handle the custom exception using except. 
# 
# Expected Output: 
# Enter employee name: Arun 
# Enter age: 15  
# 
# Error: Employee age must be between 18 and 60.


try:
    employee_name=input("Enter employee name: ")
    age=int(input("Enter age: "))

    if age<18 or age>60:
        raise Exception("Employee age must be between 18 and 60.")

except Exception as InvalidAgeError:
    print("Error:",InvalidAgeError)

else:
    print("Employee registration successful!")



# Enter employee name: g 
# Enter age: 60
# Employee registration successful!

# Enter employee name: e
# Enter age: 61
# Error: Employee age must be between 18 and 60.