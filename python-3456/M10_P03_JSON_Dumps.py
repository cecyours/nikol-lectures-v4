import json

student = {"name": "Mary","age": 21,"course": "Python"}

print(type(student))


stu_str = json.dumps(student)


print(stu_str)

print(type(stu_str))