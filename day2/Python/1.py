subjects = [ "Meeting tomorrow", "Urgent: Project Deadline", "Lunch?", "URGENT: Client Issue", "Birthday Invitation"]
new=[]
for i in range(0,len(subjects)):
    if "urgent" in subjects[i].lower():
        new.append(subjects[i])
    else:
        continue
print(new)