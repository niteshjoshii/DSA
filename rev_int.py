#ip=123
#op=321
#bruteforce solution
x=int(input("enter"))
rev=0
temp=x
while(x!=0):
    rem=x%10
    rev=rev*10+rem
    x=x//10
print(rev)
#optimized solution
#handling negative values
x=int(input("enter"))
if x<0:
    pre=-1
else:
    pre=1
rev=int(str(abs(x))[::-1])
print(pre*rev)