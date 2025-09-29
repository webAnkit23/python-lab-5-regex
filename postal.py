import re
s=  input("enter postal number : ").upper()
pattern = re.compile(r"^[1-9][0-9]{5}$")
print(bool(pattern.fullmatch(s)))