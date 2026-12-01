class Doctor:
    def __init__(self,doctor_name,specialization):
        self.doctor_name=doctor_name
        self.specialization=specialization

class Hospital:
    def __init__(self,hospital_name,doctor):
        self.hospital_name=hospital_name
        self.doctor=doctor

    def display_hospital(self):
        print("===========HOSPITAL AND DOCTOR INFORMATION===========")
        print("Hospital Name: ",self.hospital_name)
        print("Doctor Name: ",self.doctor.doctor_name)
        print("Specialization: ",self.doctor.specialization)


d_n=input("Enter doctor name: ")
s=input("Enter specialization: ")
h_n=input("Enter hospital name: ")

d1=Doctor(d_n,s)
h1=Hospital(h_n,d1)

h1.display_hospital()

del h1
#even though h1 is deleted d1 is independent class works