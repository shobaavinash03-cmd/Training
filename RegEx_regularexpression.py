import re

# text="hello world"
# # m=re.match("hello",text)
# m=re.match("world",text)
# s=re.search("world",text)
# print(m)
# print(s)

find="my number is 76655 and my pin is 34649"
digit=re.findall(r'\d+',find)
let=re.findall(r"\D+",find)
a=re.search(r".*n",find)
print(a)
