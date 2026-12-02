class Processor:
    def __init__(self,processor_name,speed):
        self.processor_name=processor_name
        self.speed=speed

class Laptop:
    def __init__(self,brand,ram,processor_name,speed):
        self.brand=brand
        self.ram=ram
        self.processor=Processor(processor_name,speed)

    def display_laptop(self):
        print("===========LAPTOP SPECIFICATIONS===========")
        print("Brand: ",self.brand)
        print("RAM: ",self.ram)
        print("Processor Name: ",self.processor.processor_name)
        print("Processor Speed: ",self.processor.speed)


p_n=input("Enter processor name: ")
s=float(input("Enter processor speed: "))
b=input("Enter laptop brand: ")
r=input("Enter RAM size: ")

l1=Laptop(b,r,p_n,s)

l1.display_laptop()

del l1
#it will delete both classes activation record 