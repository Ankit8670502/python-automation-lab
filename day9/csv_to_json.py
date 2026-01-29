import json
import csv
js=[]
with open("students.csv","r") as file:
    reader=csv.DictReader(file)
    for row in reader:
        for key,value in row.items():
            if key!="name":
                row[key]=int(value)
        js.append(row)
#print(js)
with open("students.json","w") as f:
    json.dump(js,f,indent=4)

for student in js:
    total=0
    count=0
    for key,value in student.items():
        if key!="name":
            total=total+value
            count+=1
    avg=total/count
    #print(f"{student.get("name")} : {avg}")
sorted_students=sorted(js,key=lambda x:x.get("math"),reverse=True)
print(sorted_students)
for s in sorted_students:
    print(f"{s.get("name")} : {s.get("math")}")