
import re
s=  input("enter mac address : ").upper()
pattern = re.compile(r'^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$|^([0-9A-Fa-f]{4}\.){2}([0-9A-Fa-f]{4})$')
print(bool(pattern.fullmatch(s)))