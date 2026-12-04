class Student:
    def __init__(self , name , age):
        self.name = name
        self.age = age

    def display(self):
        print(f'Name : {self.name} *** Age : {self.age}')







s1  =  Student("Mary" , 21)
s2  =  Student("Yashraj" , 22)



s1.display()


s2.display()


