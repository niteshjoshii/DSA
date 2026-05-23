#i/p=aaabbcc
#p/p=a3b2c2
str1="aaabbcc"
count=1                               
result=""
for i in range(len(str1)-1):
    if str1[i]==str1[i+1]:
        count+=1
    else:
        result+=str1[i]+str(count)
        count=1
result+=str1[-1]+str(count)

print(result)
# a0 a1 coun++ 2
#a1 a2 count 3
#a2 a3 result=a3b2c2
