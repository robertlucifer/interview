def returing_union(arr1, arr2):
    arr1 = set(arr1)
    arr2 = set(arr2)

    return list(arr1.union(arr2))

print(returing_union([1,2,2,1],[2,2]))