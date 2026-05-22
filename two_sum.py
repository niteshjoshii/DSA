#ip=[2,7,11,15] [3,3]
#op=[0,1]
x=[]
a=list(map(int,input().split()))
b=int(input("enter sum"))
for i in range(0,len(a)):
    for j in range(i+1,len(a)): #i+1 taki loop mai same index kabhi aaye hi na
        if a[i]+a[j]==b:
             x.append(i)
             x.append(j)
print(x)
