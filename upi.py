import re
s  = input("enter upi id : ")

pattern = re.compile(r'^[a-zA-Z0-9.\-] '){2,256}@[a-zA-Z]{2,64}$')

print(bool(pattern.fullmatch(s)))