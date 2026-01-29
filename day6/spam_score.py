emails = [
    {"sender": "HR", "subject": "Interview", "body": "Tomorrow 10AM"},
    {"sender": "Amazon", "subject": "Offer Letter", "body": "Congrats!"},
    {"sender": "Spam", "subject": "Win iPhone", "body": "Click here"},
    {"sender": "Manager", "subject": "Meeting", "body": "Project update"}
]
spam_keywords = ["win", "click", "offer", "free", "money"]
spam_folder=[]
inbox=[]
for email in emails:
    spam_score=0
    text=(email.get("subject")+" "+email.get("body")).lower()
    for word in spam_keywords:
        if word in text:
            #spam_folder.append(email)
            spam_score+=1

    if spam_score>=2:
        spam_folder.append(email)
    else:
        inbox.append(email)
print(f"Spam : {spam_folder}")
print(f"Inbox : {inbox}")