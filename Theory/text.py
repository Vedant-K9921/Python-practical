text="""
My Name Is VK
Me number is 9921099909
"""

num=[]
for word in text.split():
    if word.isdigit():
        num.append(word)

import re
text = "My contact number is 9876543210"
result = re.findall(r'\d+', text)
print(result)

text="Python is powerful"
print(re.findall("Python",text))
print(re.findall("power",text))

text="a aa aaa aaaa b ab abb"
print(re.findall(r'a*',text))
print(re.findall(r'a+',text))
print(re.findall(r'a?',text))

text="PyThon123 Java456 C++"
print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]+',text))

text="I like Python and Java"
pattern=r"Java|Python"
print(re.findall(pattern,text))

text="2025-12-16"
pattern=r"(\d{4})-(\d{2})-(\d{2})"

text="""
Contact : 9812345678
Contact : +91 9812345678
Contact : 1234567890
"""
pattern=r"\b(?:\+91[\s-]?)?[6-9]\d{9}\b"

print(re.findall(pattern,text))


text="""12,23,2024
12/23/2010
12-23-2020
"""
pattern=r"\b\d{2}[-/]\d{2}[-/]\d{4}\b"
dates=re.findall(pattern,text)
print(dates)