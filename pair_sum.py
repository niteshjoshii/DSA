#arr = [1,2,7,8,6,3] k = 9
#Output: [2,7] [1,8] [6,3]
arr=[1,2,7,8,6,3]
k=9
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==k:
            print([arr[i],arr[j]],end=" ")
        