a=list(map(int,input().split()))
A=[]
for i in a:
    A.append(a.count(i))
B=[]
for i in a:
    if a.count(i)==max(A):
        B.append(i)
print(min(B))            