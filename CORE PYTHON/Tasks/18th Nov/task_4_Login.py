# Task 4: Login Authentication System 
# 
# Scenario: Create a login system with username and password validation. 
# 
# Requirements: 
# 1. Store a predefined username and password. 
# 2. Ask the user to enter login credentials. 
# 3. Handle invalid login attempts. 
# 4. Allow only 3 attempts. 
# 5. Raise an exception when all attempts are exhausted. 
# 6. Display a successful login message when credentials match. 
# 
# 
# Expected Output: 
# Enter username: Rahul 
# Enter password: 1234  
# 
# Invalid credentials! Attempts remaining: 2 


username_og="Varshitha M S"
password_og="12@Varsha"

attempts=3

while attempts>0:
    try:
        username=input("Enter username: ")
        password=input("Enter password: ")

        if username!=username_og or password!=password_og:
            attempts-=1
            raise Exception("Invalid credentials!")

    except Exception as e:
        if attempts>0:
            print(e,"Attempts remaining:",attempts)
        else:
            print("All login attempts exhausted!")

    else:
        print("Login successful!")


    


#     Enter username: w
# Enter password: 2
# Invalid credentials! Attempts remaining: 2
# Enter username: e
# Enter password: 3
# Invalid credentials! Attempts remaining: 1
# Enter username: r
# Enter password: 5
# All login attempts exhausted!


# Enter username: Varshitha M S
# Enter password: 12@Varsha
# Login successful!