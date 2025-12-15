def arrangingzero(a):
    l = 0
    for x in range (len(a)):
        if a[x]:
            a[l],a[x] = a[x],a[l]
            l+=1    
    return a

print(arrangingzero([0,1,0,3,12]))