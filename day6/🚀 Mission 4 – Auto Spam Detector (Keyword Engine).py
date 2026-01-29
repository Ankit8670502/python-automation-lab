emails = [
    {"sender": "HR", "subject": "Interview", "body": "Tomorrow 10AM"},
    {"sender": "Amazon", "subject": "Offer Letter", "body": "Congrats!"},
    {"sender": "Spam", "subject": "Win iPhone", "body": "Click here"},
    {"sender": "Manager", "subject": "Meeting", "body": "Project update"}
]
spam_keywords = ["win", "click", "offer", "free", "money"]
spam_folder=[]
for email in emails:
    text=(email.get("subject")+" "+email.get("body")).lower()
    for word in spam_keywords:
        if word in text:
            spam_folder.append(email)
            break
print(f"spam : {spam_folder}")
