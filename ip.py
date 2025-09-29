import re
s=  input("enter id address")
pattern = re.compile(r'^([0-2][0-5][0-5])\.[0-2][0-5]{2}\.[0-2][0-5]{2}$')
print(bool(pattern.fullmatch(s)))