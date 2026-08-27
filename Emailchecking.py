import re

emails=[]
for i in range(5):
    emails.append((input()))

for email in emails:
    if email.count("@")!=1:
        print("Invalid input")
    else:
        username,rest=email.split("@")
        if rest.count(".")!=1:
            print(email, "Invalid input")
            break
        else:
            rest1, rest1= rest.split(".")
            pattern=r"^[a-zA-Z0-9_-]+@[a-zA-Z0-9]+\.[a-zA-Z]{1,3}$"
            if re.fullmatch(pattern, email):
                print("valid")
            else:
                print("Invalid")
