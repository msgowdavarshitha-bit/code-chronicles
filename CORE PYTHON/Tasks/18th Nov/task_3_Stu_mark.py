# Task 3: Student Marks Validation 
# 
# Scenario: Create a student marks validation program. 
# 
# Requirements: 
# 1. Get student name and marks from the user. 
# 2. Marks should be between 0 and 100. 
# 3. Handle invalid input. 
# 4. Raise an exception if marks are below 0 or above 100. 
# 5. Display the student's result if the marks are valid. 
# 
# 
# Expected Output: 
# Enter student name: Rahul 
# Enter marks: 120  
# Error: Marks must be between 0 and 100.                                                                                       

def student():
    try:
        name=input("Enter the name of the student: ")
        marks=int(input("Enter the marks of the student: "))

        if marks<0 or marks>100:
            raise Exception("Error: Make sure your marks should be between 0-100")
        else:
            print("Name of the student: ",name)
            print("Marks of the student: ",marks)
    except Exception as e:
        print(e)

student()