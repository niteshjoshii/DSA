def pallendrome(s):
    if len(s)==1:
        return True
    else:
        if s[0]==s[-1]:
            return ( pallendrome(s[1:-1]))
s=str(input("enter String "))
if pallendrome(s)==True:
    print("Pallendrome")
else:
    print("Not pallendrome")