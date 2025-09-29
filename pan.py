import re
s=  input("enter pan number : ").upper()
pattern = re.compile(r'^[A-Z]{5}[0-9]{4}[A-Z]$')
print(bool(pattern.fullmatch(s)))