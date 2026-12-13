a=list(map(str,input().split()))
A=[]
B=[]
for i in(a):
    if i not in A:
        A.append(i)
for i in A:
    B.append(a.count(i))
d={}
for i in range(len(A)):
    d[A[i]]=B[i]
print(d)                
