import re
s=  input("enter subject code : ").upper()
pattern = re.compile(r'^[A-Z]{2}[0-9]{3}|[a-z]{2}[0-9]{3}$')
print(bool(pattern.fullmatch(s)))