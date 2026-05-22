#I=1
#V=5
#X=10
#L=50
#C=100
#D=500
#M=1000
#xi=10+1=11
#xv=10+5
#1050=ml
#using dictionary
keys=["I","IV","V","IX","X","L","C","D","M"]
values=[1,4,5,9,10,50,100,500,1000]
x=dict(zip(keys,values))
a=list(input("enter").upper())
print(a)
res=0
for i in range(0,len(a)):
    if i<len(a)-1 and x[a[i]] <= x[a[i+1]]:
        res-=x[a[i]]
    else:
       res+=x[a[i]]
print(res)
