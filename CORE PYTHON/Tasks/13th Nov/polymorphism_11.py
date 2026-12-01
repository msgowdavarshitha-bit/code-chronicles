# Task 11: Food Ordering System 
# Concept: Polymorphism – Method Overriding 
# 
# Question: Create three classes representing different food items: 
#   ● Pizza ● Burger ● Biryani 
# 
# Each class must contain a method named prepare(). 
# 
# Expected Output: 
# Preparing pizza 
# Preparing burger 
# Preparing biryani 
# 
# 
# Create a common function: 
# def order_food(food):     
#   food.prepare() 
# 
# 
# Requirements: 
# 1. Implement the prepare() method in all three classes. 
# 2. Create objects for Pizza, Burger, and Biryani. 
# 3. Pass each object to the order_food() function.
#  None                                                                                                                                   
# 
# 
# 4. Demonstrate how the same function behaves differently for different objects. 


class Pizza:
    def prepare(self):
        print("Preparing pizza")


class Burger:
    def prepare(self):
        print("Preparing burger")


class Biryani:
    def prepare(self):
        print("Preparing biryani")


def order_food(food):
    food.prepare()


p=Pizza()
b=Burger()
bi=Biryani()

order_food(p)
order_food(b)
order_food(bi)





# Preparing pizza
# Preparing burger
# Preparing biryani