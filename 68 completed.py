s=input('')
A=[]
for i in range(len(s)-1):
    if s[i]!=' ':
        A.append(i)
for i in range(len(A)-1):
    s.replace(s[A[i]+1],s[A[i+1]-1])
print(s)    


