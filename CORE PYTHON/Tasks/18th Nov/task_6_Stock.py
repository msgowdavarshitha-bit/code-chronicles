# Task 6: Product Stock Management 
# Scenario: Create an inventory management system. 
# 
# Requirements: 
# 1. Store product name and available stock. 
# 2. Ask the user to enter the required quantity. 
# 3. Handle invalid quantity input. 
# 4. Raise an exception if requested quantity exceeds available stock.                                                                                                      
# 5. Update stock after successful purchase. 
# 6. Display remaining stock. 
# 
# Expected Output: 
# Product: Laptop 
# Available Stock: 10 
# Enter quantity: 15  
# Error: Requested quantity exceeds available stock. 
# 
# Concepts interns should use Concept Where to use try Code that may cause an error except Handle errors else Execute when no exception occurs finally Execute whether an error occurs or not raise Manually trigger an exception


product_name="Dell Laptop"
stock=28

print("Product:",product_name)
print("Available Stock:",stock)

try:
    quantity=int(input("Enter quantity: "))

    if quantity<=0:
        raise ValueError("Quantity must be greater than zero")

    if quantity>stock:
        raise Exception("Requested quantity exceeds available stock")

except ValueError as e:
    print("Error:",e)

except Exception as f:
    print("Error:",f)

else:
    stock-=quantity
    print("Purchase successful!")
    print("Remaining stock:",stock)

finally:
    print("Stock management process completed.")





# Product: Dell Laptop
# Available Stock: 28
# Enter quantity: 10
# Purchase successful!
# Remaining stock: 18
# Stock management process completed.

# Product: Dell Laptop
# Available Stock: 28
# Enter quantity: 30
# Error: Requested quantity exceeds available stock
# Stock management process completed.