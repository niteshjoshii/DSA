n=int(input("enter no"))
x=0
for i in range(2,n):
    if i%2==0:
        x=1
        break
if x==0:
    print("prime")
else:
    print("Not Prime")
    