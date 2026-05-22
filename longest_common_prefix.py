#ip=["flower","fly","flight"]
#op=fl
c=0
a=eval(input("enter ").lower())
prefix=""
if not a or "" in a:
    print("ITS AN EMPTY STRING")
else:
    for i in a:
        if(len(i)<len(prefix) or prefix==""):
            prefix=i
    while(True):
        for i in a:
            if i[:len(prefix)]==prefix:
                c+=1
                if c==len(a):
                    print(prefix)
                    break
            else:
                prefix=prefix[:len(prefix)-1]
                c=0
                if prefix=="":
                    print("ITS AN EMPTY STRING")
                    break
