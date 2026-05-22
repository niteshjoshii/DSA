def splitt(arr):
    if len(arr)==1:
        return arr
    else:
        mid=len(arr)//2
        return splitt(arr[:mid]) , splitt(arr[mid:])
splitt([1,2,3,4,5])
