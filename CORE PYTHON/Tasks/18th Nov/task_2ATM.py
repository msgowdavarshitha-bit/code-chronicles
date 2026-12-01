# Task 2: ATM Withdrawal System 
# 
# Scenario: Create a simple ATM withdrawal program. 
# 
# Requirements: 
# 1. Set the initial balance to ₹10,000. 
# 2. Ask the user to enter the withdrawal amount. 
# 3. Handle ValueError for invalid input. 
# 4. Raise an exception if the withdrawal amount is greater than the balance. 
# 5. Raise an exception if the withdrawal amount is zero or negative. 
# 6. Display the remaining balance after successful withdrawal. 
# 
# Expected Output: 
# Available Balance: 10000 
# Enter withdrawal amount: 12000  
# Error: Insufficient balance! 


def atm():
    balance=10000
    try:
        amount=int(input("Enter the amount you want to withdraw: "))
        if amount>balance:
            raise Exception("Error:Insufficient balance")
        elif amount<1:
            raise Exception("Error: enter valid amount")
        else:
            remaining_balance=balance-amount
            print("Successful transaction...")
            print("Your account balance is: ",remaining_balance)

    except Exception as e:
        print("Error",e)   #it is important to use the e here keep in....mind.......

atm()
