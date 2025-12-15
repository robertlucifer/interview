def quick_srot(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr.pop()
    
    item_greater = []
    item_lower = []
    for x in arr:
        if x > pivot:
            item_greater.append(x)
        else:
            item_lower.append(x)
    return quick_srot(item_lower) + [pivot] + quick_srot(item_greater)

print(quick_srot([7, 2, 9, 1, 5, 3]))