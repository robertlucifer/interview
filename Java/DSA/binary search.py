def binary_search(arr, traget):
    l , r = 0 , len(arr)-1

    while l <= r:
        m = ( l + r) // 2
        if  traget < arr[m]:
            r = m -1
        elif traget > arr[m]:
            l = m +1
        else:
            return m + 1
    return False

print(binary_search([-1,0,3,5,9,12], 0))
