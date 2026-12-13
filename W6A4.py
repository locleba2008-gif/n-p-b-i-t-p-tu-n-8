s=input()
d={}

for i in s.split():
    key,value=i.split(':')
    if key not in d:
        d[key]=[]
    d[key].append(value)
print(d)        



