import json

with open("../day9/students.json") as file:
    data=json.load(file)
for student in data:
    if student["math"]>80:
        print(f"{student.get("name")} scored {student.get("math")} in maths")