def unique_elements(array):
    result = []
    for x in array:
        if array.count(x) == 1:
            result.append(x)
    return result

arr = [2, 3, 2, 4, 5, 5, 6]
print(unique_elements(arr))