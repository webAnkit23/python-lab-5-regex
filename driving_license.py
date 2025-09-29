import re
s=  input("enter license number : ").upper()
pattern = re.compile(r"^[A-Z]{2}\d{2}\d{11}$")
print(bool(pattern.fullmatch(s)))