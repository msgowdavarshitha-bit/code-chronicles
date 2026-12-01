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