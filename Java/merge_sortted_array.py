def merage_array(a,b):
    i = j = 0
    result=[]
    while i< len(a) and j < len(b):
        if a[i]<=b[j]:
            result.append(a[i])
            i+=1
        else:
            result.append(b[j])
            j+=1

    result.extend(a[i:])
    result.extend(b[j:])
    return result


a = [1, 3, 5, 7]
b = [2, 4, 6, 8]

print(merage_array(a, b))

