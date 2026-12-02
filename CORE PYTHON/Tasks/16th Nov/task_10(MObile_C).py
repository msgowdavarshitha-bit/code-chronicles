class Battery:
    def __init__(self,capacity,battery_type):
        self.capacity=capacity
        self.battery_type=battery_type

class Mobile:
    def __init__(self,brand,model,capacity,battery_type):
        self.brand=brand
        self.model=model
        self.battery=Battery(capacity,battery_type)

    def display_mobile(self):
        print("===========MOBILE SPECIFICATIONS===========")
        print("Brand: ",self.brand)
        print("Model: ",self.model)
        print("Battery Capacity: ",self.battery.capacity)
        print("Battery Type: ",self.battery.battery_type)


b=input("Enter mobile brand: ")
m=input("Enter mobile model: ")
c=input("Enter battery capacity: ")
b_t=input("Enter battery type: ")

m1=Mobile(b,m,c,b_t)

m1.display_mobile()

del m1 