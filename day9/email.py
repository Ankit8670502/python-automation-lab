import csv
import json

emails=[]
with open("emails.csv","r") as file:
    reader=csv.DictReader(file)
    for row in reader:
        emails.append(row)
with open("email.json","w") as f:
    json.dump(emails,f,indent=4)
category=''
user_preferences = {
    "important_senders": ["boss", "bank"],
    "spam_keywords": ["sale", "discount", "offer"]
}
print(emails)
for email in emails:
    email["sender"]=email.get("sender").lower()
    email["subject"]=email.get("subject").lower()
    email["body"]=email.get("body").lower()

    sender=email.get("sender")
    subject=email.get("subject")
    body=email.get("body")

    if 'password' in body:
        category="security"

    elif sender in user_preferences["important_senders"]:
        category="important"

    elif any(word in subject for word in user_preferences["spam_keywords"]):
        category="spam"

    else:
        category="normal"

    email["category"]=category
print(emails)