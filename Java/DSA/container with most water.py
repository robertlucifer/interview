def maxArea1(arr):
    result = 0
    for x in range(len(arr)):
        for y in range(x+1,len(arr)):
            area = (y-x) * min(arr[x],arr[y])
            result = max(result,area)

    return result    
    



def maxArea(arr):
    res = 0
    l , r = 0 , len(arr) -1

    while l < r:
        area = (r - l) * min(arr[r],arr[l])
        res = max(res,area)
        if arr[l]<arr[r]:
            l+=1
        else:
            r-=1
    return res


print(maxArea([1,8,6,2,5,4,8,3,7]))