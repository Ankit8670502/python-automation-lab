emails = [
    {"sender": "HR", "subject": "Interview", "body": "Tomorrow 10AM"},
    {"sender": "Amazon", "subject": "Offer Letter", "body": "Congrats!"},
    {"sender": "Spam", "subject": "Win iPhone", "body": "Click here"},
    {"sender": "Manager", "subject": "Meeting", "body": "Project update"}
]
#sub=[email.get("subject") for email in emails if "Spam" not in email.get("sender") and "Offer" in email.get("subject")]
sub=[email.get("subject").upper() for email in emails]
print(sub)
s=[email.get("sender") for email in emails if len(email.get("subject"))>7]
print(s)
formatted=[f"{email.get("sender")} {email.get("subject")} {email.get("body")}" for email in emails]
print(formatted)