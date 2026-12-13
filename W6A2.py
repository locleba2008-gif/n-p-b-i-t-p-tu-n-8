a=list(map(int,input().split()))
A=[]
tong=0
for i in range(len(a)):
    tong+=a[i]
    A.append(tong)
print(A)    