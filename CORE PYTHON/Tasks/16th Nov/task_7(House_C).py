class Room:
    def __init__(self,room_type,area):
        self.room_type=room_type
        self.area=area

class House:
    def __init__(self,house_name,location,room_type,area):
        self.house_name=house_name
        self.location=location
        self.room=Room(room_type,area)

    def display_house(self):
        print("===========HOUSE AND ROOM INFORMATION===========")
        print("House Name: ",self.house_name)
        print("Location: ",self.location)
        print("Room Type: ",self.room.room_type)
        print("Room Area: ",self.room.area)


r_t=input("Enter room type: ")
a=float(input("Enter room area: "))
h_n=input("Enter house name: ")
l=input("Enter location: ")

h1=House(h_n,l,r_t,a)

h1.display_house()

del h1
#if i delete h1 reference to class house the room class activation record is also deleted and we cannot access it