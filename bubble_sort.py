def swap(a,b):
    temp=a
    a=b
    b=temp
    return a,b
def bubble_sort(arr):
    i=len(arr)
    for p in range(i-1):
        for k in range(i-1):
            if arr[k]>arr[k+1]:
                arr[k],arr[k+1]=swap(arr[k],arr[k+1])
        i-=1
    return arr
print(bubble_sort([8,6,4,2,1]))
    
    
    