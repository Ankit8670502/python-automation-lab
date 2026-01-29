from datetime import datetime, timedelta
import time
emails = [
    {"name": "HR", "sent_date": datetime(2026, 1, 18), "replied": False},
    {"name": "Manager", "sent_date": datetime(2026, 1, 23), "replied": True},
    {"name": "Recruiter", "sent_date": datetime(2026, 1, 15), "replied": False},
    {"name": "CTO", "sent_date": datetime(2026, 1, 5), "replied": False}
]
today=datetime(2026,1,25)
for email in emails:
    name = email["name"]
    sent_date = email["sent_date"]
    replied = email["replied"]
    print("Analyzing response status...")
    time.sleep(1)
    print("Calculating delay...")
    time.sleep(1)
    days_passed=(today-sent_date).days
    if replied==True:
        print(f"Archive email from {name}")
    elif days_passed>10 and name=="CTO":
        print(f"⚠ High priority executive escalation {name}")
    elif days_passed>14:
        print(f"Escalate {name}")
    elif days_passed>7:
        print(f"Mark Urgent {name}")
    elif days_passed>3:
        print(f"Send Follow-up {name}")
    else:
        print("No action")
