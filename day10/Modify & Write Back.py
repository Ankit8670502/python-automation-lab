import json

with open("gmail.json","r") as file:
    data=json.load(file)
for mess in data["messages"]:
    mess["id"]=int(mess["id"])
    mess["id"]=mess["id"]+5

with open("update_gmail.json","w") as f:
    json.dump(data,f,indent=4)