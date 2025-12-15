def intersection(arr1,arr2):
    arr1 = set(arr1)
    arr2 = set(arr2)
    duplicates = []

    for x in arr1:
        for y in arr2:
            if x == y :
                duplicates.append(x)
    return duplicates



def intersection2(arr1, arr2):
    hashset= set(arr1)

    result = []
    for x in arr2:
        if x in hashset:
            result.append(x)
            hashset.remove(x)
    return result

print(intersection2([1,2,2,1],[2,2]))