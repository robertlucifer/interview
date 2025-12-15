def rotate_array(arr,k):
    rotation = k%len(arr)
    return arr[-rotation:]+arr[:-rotation]

print(rotate_array([1,2,3,4,5,6,7],3))