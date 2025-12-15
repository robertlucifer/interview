def first_unique(arr):
    result_dict= {}

    for x in arr:
        if x not in result_dict:
            result_dict[x] = 1
        else:
            result_dict[x]+=1
    for y, i in enumerate(arr):
        if result_dict[i] == 1:
            return y
    return -1
   

print(first_unique("leetcode"))