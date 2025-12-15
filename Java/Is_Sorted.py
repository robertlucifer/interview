def sorted_arry(a):
    for x in range (1,len(a)):
        if a[x-1]>a[x]:
            return False
    return True

print(sorted_arry([1,2,3,4,5,6,6]))