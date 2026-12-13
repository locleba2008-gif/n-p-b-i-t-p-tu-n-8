a=tuple(map(int,input().split()))
A=[]
B=[]
for i in a:
    if i%2==0:
        A.append(i)
    else:
        B.append(i)
print(tuple(A))
print(tuple(B))            
