def mergeList(list1, list2):
    list1 = sorted(list1 or [])
    list2 = sorted(list2 or [])
    
    i = j = 0
    result = []
    
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    
    result.extend(list1[i:])
    result.extend(list2[j:])
    
    return result

print(mergeList([1, 3, 5, -1], [0, 8, 2, 1]))
print(mergeList([99, -22, 10, 9], []))
# [-22, 9, 10, 99]
print(mergeList([4, 2], [1, 3]))
# [1, 2, 3, 4]

# One list is None
print(mergeList(None, [5, 3, 1]))
# [1, 3, 5]

print(mergeList([7, 6, 8], None))
# [6, 7, 8]

# Edge cases
print(mergeList([], []))
# []

print(mergeList([1, 1, 1], [1, 1]))
# [1, 1, 1, 1, 1]

print(mergeList([-5, -2], [-3, -1]))
# [-5, -3, -2, -1]