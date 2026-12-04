class Student:
    # Class Variable
    school = "ABC School"
    def __init__(self , name):
        self.name = name
    @classmethod
    def show_school(cls):
        print("School Name:", cls.school)


Student.show_school()