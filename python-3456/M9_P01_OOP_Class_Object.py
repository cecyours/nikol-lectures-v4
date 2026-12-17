class Student:
    def __init__(self , name , age ):
        self.name = name
        self.age = age
    def display(self):
        print("Name" ,self.name)
        print("Age" ,self.age)



s1 = Student("Priyank" , 22)
s2 = Student("Vishal" , 52)


s1.display()
s2.display()
    

