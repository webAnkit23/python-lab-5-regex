import re
s=  input("enter gst number : ").upper()
pattern = re.compile(r'^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][A-Z1-9]Z[0-9A-Z]$')
print(bool(pattern.fullmatch(s)))