import random
emails = [
    {"sender": "HR", "subject": "Interview", "body": "Tomorrow 10AM"},
    {"sender": "Amazon", "subject": "Offer Letter", "body": "Congrats!"},
    {"sender": "Spam", "subject": "Win iPhone", "body": "Click here"},
    {"sender": "Manager", "subject": "Meeting", "body": "Project update"}
]

spam = []
while emails:
    rand_email=random.choice(emails)
    print(rand_email)
    response=input("Is it a spam : Y / N ").lower()
    #if "yes" in response.lower():
    if response=="y":
        spam.append(rand_email)
        emails.remove(rand_email)
        print(f"Spam Folder : {spam}")
        print(emails)
        print()
    else:
        emails.remove(rand_email)
        print(emails)
        print()
print(f"Spam Folder : {spam}")