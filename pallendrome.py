#optimised solution
x=int(input())
rev=int(str(abs(x))[::-1])
if rev==x: print("Pallendrome")
else: print("Not Pallendrome")