import re
str='DevOps is a methodology'
pattern='Tool'
if re.search(pattern, str):
    print('Pattern found')
else:
    print('pattern not found')