import re
pattern = re.compile(r'^(A|B|AB|O)[+-]')
s=  input("enter blood group : ")

print(bool(pattern.fullmatch(s)))