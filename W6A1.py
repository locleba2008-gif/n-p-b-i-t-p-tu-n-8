a=list(map(int,input().split()))
A=[]
for i in a:
    if i not in A:
        A.append(i)
print(A)        