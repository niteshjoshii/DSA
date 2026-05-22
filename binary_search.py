arr = list(map(int, input("Enter array: ").split()))

arr = sorted(arr)

target = int(input("Enter element to search: "))

low = 0
high = len(arr) - 1

found = 0

while low <= high:

    mid = (low + high) // 2

    if target == arr[mid]:

        found = 1

        print("Found at index", mid)

        break

    else:

        if target > arr[mid]:

            low = mid + 1

        if target < arr[mid]:

            high = mid - 1


if found == 0:

    print("Not Found")

