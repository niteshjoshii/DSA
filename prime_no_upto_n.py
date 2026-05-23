n=int(input("Enter No"))
x=0
m=[]
for i in range(2,n):
    if i%2!=0:
        x=0
    else:
        x=1
    if x==0 and i not in m:
        m.append(i)
for j in range(len(m)):
    print(m[j],end=" ")