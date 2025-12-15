def reverse_string(strr):
    strings = strr.split(" ")
    
    left , right = 0,len(strings) - 1
    while left< right:
        strings[left], strings[right] = strings[right] , strings[left]
        left+= 1
        right-=1
    return " ".join(strings)

print(reverse_string("Hello To Tata"))


# q3 = [1, 2, 3, 4]
# q5 True, as both are difference object with same ValueError
# q6[::-1]
# q15 error 
