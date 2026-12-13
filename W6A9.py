l1=eval(input())
l2=eval(input())
d={}
for k,v in l1.items():
    if k not in d:
        d[k]=int(v)
    else:
        d[k]+=int(v)
for k,v in l2.items():
    if k not in d:
        d[k]=int(v)
    else:
        d[k]+=int(v)
print(dict(sorted(d.items())))        



