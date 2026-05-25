import re
passport = '450330200402181911'
result = re.findall("^\d{17}[\dx]$", passport)
if passport:
    print("是正确的身份证")
else:
    print("不是正确的身份证")