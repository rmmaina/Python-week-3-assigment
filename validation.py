# validation.py

import re

email = input("Enter Email: ")
phone = input("Enter Phone: ")
password = input("Enter Password: ")

# Email check
if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
    print("Email: Valid")
else:
    print("Email: Invalid")

# Phone check (07XXXXXXXX)
if re.match(r'^07\d{8}$', phone):
    print("Phone: Valid")
else:
    print("Phone: Invalid")

# Password check (at least 8 chars, letters + numbers)
if re.match(r'^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$', password):
    print("Password: Valid")
else:
    print("Password: Invalid")
