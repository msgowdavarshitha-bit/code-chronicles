class Developer:
    def __init__(self,name,programming_language):
        self.name=name
        self.programming_language=programming_language

class Project:
    def __init__(self,project_name,developer):
        self.project_name=project_name
        self.developer=developer

    def display_project(self):
        print("===========PROJECT AND DEVELOPER INFORMATION===========")
        print("Project Name: ",self.project_name)
        print("Developer Name: ",self.developer.name)
        print("Programming Language: ",self.developer.programming_language)


# First Developer
n1=input("Enter first developer name: ")
p1=input("Enter programming language: ")
pr1=input("Enter first project name: ")

d1=Developer(n1,p1)
project1=Project(pr1,d1)

# Second Developer
n2=input("Enter second developer name: ")
p2=input("Enter programming language: ")
pr2=input("Enter second project name: ")

d2=Developer(n2,p2)
project2=Project(pr2,d2)

project1.display_project()
project2.display_project()
