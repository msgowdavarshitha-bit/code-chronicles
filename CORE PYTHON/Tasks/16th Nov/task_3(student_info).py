# Task 3: 
# Aggregation – Student and Course 


# Create a class Course with attributes: 
# ● course_name
# ● duration
# 
#  Create a class Student with attributes: 
# ● student_name 
# ● student_id 
# ● course (Course object) 
# 
# 
# Task: Create a Course object independently and pass it to the 
# Student class. Display complete student and course information. 

class Course:
    def __init__(self,course_name,duration):
        self.course_name=course_name
        self.duration=duration

class Student:
    def __init__(self,student_name,student_id,course):
        self.student_name=student_name
        self.student_id=student_id
        self.course=course

    def info(self):
        print("+++++++++++++++++++++++++++++++++STUDENT INFORMATION+++++++++++++++++++++++++++++++++")
        print("Name of the student: ",self.student_name)
        print("ID of the student: ",self.student_id)
        print("Name of the course: ",self.course.course_name)
        print("Duration of the course: ",self.course.duration)


s_n=input("ENter the name of the student: ")
s_i=int(input("Enter the ID of the student: "))
c_n=input("Enter the name of the course: ")
c_d=int(input("Enter the course duration: "))



c1=Course(c_n,c_d)
s1=Student(s_n,s_i,c1)

s1.info()

del Student

print("AFter deletion")
print("Name of the course: ",s1.course.course_name)
print("Duration of the course: ",s1.course.duration)




# ENter the name of the student: Varshitha M S
# Enter the ID of the student: 51
# Enter the name of the course: Python
# Enter the course duration: 6
# +++++++++++++++++++++++++++++++++STUDENT INFORMATION+++++++++++++++++++++++++++++++++
# Name of the student:  Varshitha M S
# ID of the student:  51
# Name of the course:  Python
# Duration of the course:  6
# AFter deletion
# Name of the course:  Python
# Duration of the course:  6