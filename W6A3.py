a=tuple(map(int,input().split()))
k=int(input())
A=a[k:]+a[:k]
print(A)