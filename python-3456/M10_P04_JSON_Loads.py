import json
student = {
"name": "Mary",
"age": 21,
"course": "Python"
}
json_data = json.dumps(student, indent=5)
print(json_data)




# import json

# json_string = '{"name": "Mary", "age": 21, "course": "Python"}'

# data = json.loads(json_string)


# print(data['name'])



