import re

s = input("enter the color code : ")

pattern = re.compile(r'^#(([0-9a-fA-F]{3}) | [0-9a-fA-F]{6})')

print(bool(pattern.fullmatch(s)))