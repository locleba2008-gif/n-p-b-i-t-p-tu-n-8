a=list(map(int,input().split()))
duong=0
am=0
khong=0
for i in a:
    if i>0:
        duong+=1
    elif i<0:
        am+=1
    else:
        khong+=1
d={'positives':duong, 'negatives':am, 'zeros':khong}
print(d)
                
