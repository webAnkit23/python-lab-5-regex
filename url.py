import re
s=  input("enter the url : ")
pattern = re.compile(r'https?://(\S+)|(www\.\S+)')
print(bool(pattern.fullmatch(s)))