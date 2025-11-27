def bubblesort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n - 1 - i):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    return array

arr1 = [5, 2, 9, 1, 5, 6]
arr2 = [10, -3, 7, 0, 4]
arr3 = [1, 1, 1, 0, 2, 2]

print(bubblesort(arr1))
print(bubblesort(arr2))
print(bubblesort(arr3))