import csv

with open("students.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)




with open("students.csv","r") as file:
    reader_dict = csv.DictReader(file)
    for row in reader_dict:
        print(row)
