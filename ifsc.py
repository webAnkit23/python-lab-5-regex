import re
import re
s=  input("enter iifsc code : ")
pattern = re.compile(r'^[A-Z]{4}0[0-9]{5}$')
print(bool(pattern.fullmatch(s)))