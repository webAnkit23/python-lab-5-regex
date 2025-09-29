import re
s=  input("enter file name : ")
pattern = re.compile(r'^[a-zA-Z0-9]+\.[A-Z0-9-a-z]{1,4}$')
print(bool(pattern.fullmatch(s)))