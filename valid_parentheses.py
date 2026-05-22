#ip=()
#op=Valid
#ip=(]
#op=Invalid
x=0
opening=["[","(","{"]
closing=["]",")","}"]
stack=[]
parrentheses=list(input("enter parenthese"))
for i in parrentheses:
    if i in opening:
        stack.append(i)
    elif i in closing:
        if stack==[]:
            print("Invalid")
            break
        else:
            if i =="]" and stack[-1]=="[":
                stack.pop()
            elif i =="}" and stack[-1]=="{":
                stack.pop()
            elif i ==")" and stack[-1]=="(":
                stack.pop()
            else:
                print("Invalid")
                break
    else:
        x=1
if x==1:
    print("No parentheses is entered")
if stack==[]:
    print("Valid")
else:
    print("Invalid")
