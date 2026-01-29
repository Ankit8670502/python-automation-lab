import csv

with open("students.csv") as file:
    reader=csv.DictReader(file)
    for row in reader:
        math=int(row.get("math"))
        science=int(row.get("science"))
        english=int(row.get("science"))

        avg = (math+science+english)/3
        print(f"{row.get("name")}={avg}")

# Dynamic Way
count=0
total=0
with open("students.csv") as file:
    reader=csv.DictReader(file)
    for row in reader:
        for key,value in row.items():
            if key!="name":
                total=total+int(value)
                count+=1
        avg = total/count
        print(f"{row.get("name")}={avg}")