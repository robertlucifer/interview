def max_subarray(arr):
    current_sum = arr[0]
    max_sum = arr[0]
    for x in range (1, len(arr)):
        if (current_sum + arr[x])> arr[x]:
            current_sum = current_sum + arr[x]
        else:
            current_sum = arr[x]
        
        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum


print(max_subarray([-2,1,-3,4,-1,2,1,-5,4]))