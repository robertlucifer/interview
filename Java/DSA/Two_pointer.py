def move_zeros(a):
    left = 0 
    for x in range(len(a)):
        if a[x] !=0:
            a[left], a[x] = a[x],a[left]
            left+=1
    return a

print(move_zeros([1,0,0,3,4,5,6,7,9,7,0,0,5,5,4,0]))