def flatten_2d(arr):
    wynik = []
    for wiersz in arr:
        for element in wiersz:
            wynik.append(element)
    return wynik

arr1 = [
    [2, 3],
    [1, 5]
]

arr2 = [
    [5, 0, 3, 7, 5],
    [9, 0, 9, 1, 2]
]

arr3 = [
    [2, 1],
    [3, 5],
    [7, 4],
    [2, 6]
]

print(f"{flatten_2d(arr1)}")
print(f"{flatten_2d(arr2)}")
print(f"{flatten_2d(arr3)}")