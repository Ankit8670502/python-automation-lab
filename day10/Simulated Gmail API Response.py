import json
with open("gmail.json","r") as file:
    data=json.load(file)
#print(data)
count_message=0
count_imp=0
count_security=0
count_pass=0
for message in data["messages"]:
    count_message+=1
    if 'IMPORTANT' in message["labelIds"]:
        count_imp+=1
    if 'security' in message["snippet"].lower():
        count_security+=1
    if 'password' in message["snippet"].lower():
        count_pass+=1
    else:
        continue
print(count_pass,count_imp,count_security,count_message)
