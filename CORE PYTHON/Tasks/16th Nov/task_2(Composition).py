# Task 2: 
# Composition – Car and Engine 
# 

# Create a class Engine with the following attributes: 
# ● engine_type 
# ● horsepower 
# 
# 
# Create a class Car with the following attributes: 
# ● brand 
# ● model 
# ● engine (Engine object) 
# 
# Requirements: 
# 1. Create the Engine object inside the Car class. 
# 2. Create a method display_car() to display car and engine details. 
# 3. Demonstrate the Has-A relationship between Car and Engine. 
# 
# Concept: Has-A Relationship – Aggregation and Composition. 

class Engine:
    def __init__(self,engine_type,horsepower):
        self.engine_type=engine_type
        self.horsepower=horsepower

class Car:
    def __init__(self,brand,model,engine_type,horsepower):
        self.brand=brand
        self.model=model
        self.engine=Engine(engine_type,horsepower)

    def engine_info(self):
        print("===========INFO OF THE CAR AND ENGINE==============")
        print("Type of the engine: ",self.engine.engine_type)
        print("Horse Power of the engine: ",self.engine.horsepower)
        print("Brand of the car: ",self.brand)
        print("Model of the car: ",self.model)


e=input("Enter the engine type: ")
h=input("Enter the horse power of the engine: ")
b=input("Enter the brand of the car: ")
m=input("ENter the model of the car: ")

# e1=Engine(e,h)  
c1=Car(b,m,e,h)   

c1.engine_info()


del c1


#name 'c1' is not defined
# print(c1.engine.engine_type)
# print(c1.engine.horsepower)