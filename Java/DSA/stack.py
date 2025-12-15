def reverse_string(arr):
    stack = []
    for x in arr:
        stack.append(x)
    
    index = 0
    while stack:
        arr[index]= stack.pop()
        index+=1
        
    return arr

print(reverse_string(["h","e","l","l","o"]))