import re
s=  input("enter time : ")
pattern = re.compile(r'^(0?[0-9])|1[0-2][-:\.][0-5]\d\s(AM|PM|am|pm)')

print(bool(pattern.fullmatch(s)))

