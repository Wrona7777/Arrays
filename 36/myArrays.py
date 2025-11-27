def second_largest(arr):
    largest = 0
    second_largest = 0

    for i in range(len(arr)):
        if arr[i] > largest:
            largest = arr[i]
    
    for j in range(len(arr)):
        if arr[j] > second_largest and arr[j] == largest:
            second_largest = arr[j]
    
    return second_largest

def smallest_largest(arr):
    largest = -1000
    smallest = 10000

    for i in range(len(arr)):
        if arr[i] > largest:
            largest = arr[i]

    for i in range(len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]

    a_array = []
    a_array.append(smallest)
    a_array.append(largest)

    return a_array

def median(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    if n % 2 == 1:
        return arr[n // 2]
    else:
        return (arr[n // 2 - 1] + arr[n // 2]) / 2