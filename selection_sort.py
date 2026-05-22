def swap(a,b):
    temp=a
    a=b
    b=temp
    return a,b
def selection_sort(arr):
    leng=len(arr)
    for i in range(leng):
        loc=i
        for k in range(i+1,leng):
            if arr[k]<=arr[loc]:
                loc=k
        arr[i],arr[loc]=swap(arr[i],arr[loc])
    return(arr)
print(selection_sort([3,10,8,6,4,2,1]))
        
