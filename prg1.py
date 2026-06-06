from datetime import datetime
name       = "John Doe"
college    = "XYZ College"
branch     = "CSE"
internship = "Cyber Security Summer Internship"
now        = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(f"Name       : {name}")
print(f"College    : {college}")
print(f"Branch     : {branch}")
print(f"Internship : {internship}")
print(f"Date & Time: {now}")