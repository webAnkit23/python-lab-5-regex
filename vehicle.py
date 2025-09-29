import re
pattern  = re.compile(r'^[A-Z]{2}\d{2}[A-Z]{1,2}\d{4}$')

s = input("enter vehicle number : ")

print(bool(pattern.fullmatch(s)))
