a=tuple(map(str,input().split()))
A=[]
B=[]
if len(a)==1:
    so_dau=a[0]
    so_cuoi=a[0]
    tuple_a=a
else:
    for i in range(len(a)):
        if i==0 or i==len(a)-1:
            A.append(a[i])   
            B.append(a[i])
        else:
            B.append(a[i])
    for i in range(len(A)):
        so_dau=A[0]
        so_cuoi=A[1]
        tuple_a=tuple(B[::-1])
print(so_dau,so_cuoi,tuple_a)                



