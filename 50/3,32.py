arr = [
    [10, 20, 30, 40, 50],
    [11, 22, 33, 44, 55],
    [99, 88, 77, 66, 55]
]

print("Przed zamianą:")
for wiersz in arr:
    print(wiersz)

temp = arr[0]
arr[0] = arr[-1]
arr[-1] = temp

print("Po zamianie:")
for wiersz in arr:
    print(wiersz)