def longest_substring(a):
    l = 0
    result = 0
    charset =set()
    for r in range (len(a)):
        while a[r] in charset:
            charset.remove(a[r])
            l+=1
        charset.add(a[r])
        result = max(result, r -l +1)
    return result

print(longest_substring("abcabcbb"))