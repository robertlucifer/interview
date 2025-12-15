def second_largest(arr):
    first = second = arr[0]

    for x in arr:
        if x > first:
            second = first
            first = x
        elif x > second:
            second = x
        
    return second if first!= second else None


print(second_largest([2,7,11,15]))