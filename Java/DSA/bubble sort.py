def bubble_sort(arr):
    arr_len = len(arr) - 1
    sortted = False

    while not sortted:
        sortted = True
        for x in range (0,arr_len):
            if arr[x]> arr[x+1]:
                sortted = False
                arr[x] , arr[x+1] = arr[x+1] , arr[x]
    return arr

print(bubble_sort([3, 4, 1, 5,5]))