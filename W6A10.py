a=list(map(int,input().split()))
k=int(input())
A=[]
for i in range(len(a)-1):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==k:
            A.append((a[i],a[j]))
B=[]
for i in A:
    if i not in B:
        B.append(i)
for i in range(len(B)-1):
    if B[i][0]>B[i+1][0]:
         B[i],B[i+1]= B[i+1],B[i]
print(B)         
