emails = [
    {"sender": "HR", "subject": "Interview", "body": "Tomorrow 10AM"},
    {"sender": "Amazon", "subject": "Offer Letter", "body": "Congrats!"},
    {"sender": "Spam", "subject": "Win iPhone", "body": "Click here"},
    {"sender": "Manager", "subject": "Meeting", "body": "Project update"}
]
search=input("Enter keyword : ").lower()
res=[f"{email.get("sender")}:{email.get("subject")}" for email in emails if search in email.get("body").lower() or search in email.get("subject").lower()]
if not res:
    print("Nothing found")
else:
    print(res)