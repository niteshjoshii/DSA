str1="aaabbcc"
string=list(str1)
x=[]
for i in string:
    if i not in x:
        x.append(i)
        x.append(str(string.count(i)))
print("".join(x))