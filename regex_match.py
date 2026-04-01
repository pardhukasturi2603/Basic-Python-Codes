import re
str='DevOps is process'
str1='DevOps is a process'
if re.match(str,str1):
    print('both are macthed')
else:
    print("both are not matched")