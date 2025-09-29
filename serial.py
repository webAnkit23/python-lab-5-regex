import re
s=  input("enter serial number: ")

pattern = re.compile(r'^[A-Z0-9\-_]{6,20}')

print(pattern.fullmatch(s))
