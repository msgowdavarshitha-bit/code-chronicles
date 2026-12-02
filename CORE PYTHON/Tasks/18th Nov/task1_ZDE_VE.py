# Task 1: Division Calculator (Basic) 
# 
# Scenario: Create a simple calculator that divides two numbers. 
# Requirements: 
# 1. Get two numbers from the user. 
# 2. Divide the first number by the second number. 
# 3. Handle ZeroDivisionError if the second number is zero. 
# 4. Handle ValueError if the user enters invalid input. 
# 5. Display a proper error message. 
# 
# Expected Output: 
# Enter first number: 20 
# Enter second number: 0  
# Error: Cannot divide a number by zero. 

try:
    a=int(input("Enter the first value: "))
    b=int(input("Enter the second value: "))

    print(a/b)
except ZeroDivisionError as z:
    print("Error: Cannot divide a number by zero")
except ValueError as v:
    print("Error: Please enter a valid input")
except Exception as e:
    print("Its a error")#----> for other errors