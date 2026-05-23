def check_armstrong(n):
    temp=n
    sum=0
    while temp != 0:
        rem=temp%10
        sum+=rem**3
        temp//=10
    if sum==n:
        return "Armstrong"
    else:
        return "Not Armstrong"
print(check_armstrong(153))

