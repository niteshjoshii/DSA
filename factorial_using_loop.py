def fact(n):
    if n==0 or n==1:
        return 1
    else:
        x=1
        for i in range(n,1,-1):
            x=x*i
        return(x)
print(fact(3))

