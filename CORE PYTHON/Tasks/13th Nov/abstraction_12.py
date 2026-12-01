# Abstraction 
# Task 12: Food Ordering System Using Abstraction 
# 
# Concept: Abstract Class + Abstract Methods 
# 
# Question: Create an abstract class Food using the ABC module. 
# Define the following abstract methods: ● prepare() ● serve() 
# 
# Create the following child classes: ● Pizza ● Burger ● Biryani 
# 
# Each child class must provide its own implementation of both abstract methods. 
# 
# Expected Output: 
# Pizza: 
# Preparing pizza 
# Serving pizza 
# 
# Burger: 
# Preparing burger 
# Serving burger 
# 
# Biryani: 
# Preparing biryani 
# Serving biryani 
# 
# 
# Requirements: 
# 1. Import ABC and abstractmethod. 
# 2. Create an abstract class Food. 
# 3. Define abstract methods prepare() and serve(). 
# 4. Implement both methods in all child classes. 
# 5. Create objects for all three child classes. 
# 6. Call the methods using each object. 


from abc import ABC, abstractmethod

class Food(ABC):

    @abstractmethod
    def prepare(self):
        pass

    @abstractmethod
    def serve(self):
        pass


class Pizza(Food):
    def prepare(self):
        print("Preparing pizza")

    def serve(self):
        print("Serving pizza")


class Burger(Food):
    def prepare(self):
        print("Preparing burger")

    def serve(self):
        print("Serving burger")


class Biryani(Food):
    def prepare(self):
        print("Preparing biryani")

    def serve(self):
        print("Serving biryani")


p=Pizza()
b=Burger()
bi=Biryani()


print("Pizza:")
p.prepare()
p.serve()

print()

print("Burger:")
b.prepare()
b.serve()

print()

print("Biryani:")
bi.prepare()
bi.serve()


# Pizza:
# Preparing pizza
# Serving pizza

# Burger:
# Preparing burger
# Serving burger

# Biryani:
# Preparing biryani
# Serving biryani