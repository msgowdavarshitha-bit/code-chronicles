class RAM:
    def __init__(self,size,ram_type):
        self.size=size
        self.ram_type=ram_type

class Computer:
    def __init__(self,computer_name,size,ram_type):
        self.computer_name=computer_name
        self.ram=RAM(size,ram_type)

    def display_computer(self):
        print("===========COMPUTER CONFIGURATION===========")
        print("Computer Name: ",self.computer_name)
        print("RAM Size: ",self.ram.size)
        print("RAM Type: ",self.ram.ram_type)


s=input("Enter RAM size: ")
r=input("Enter RAM type: ")
c=input("Enter computer name: ")

c1=Computer(c,s,r)

c1.display_computer()

del c1 #Both classes deleted