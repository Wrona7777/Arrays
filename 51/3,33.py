arr = [
    [10, 20, 30, 40, 50],
    [11, 22, 33, 44, 55],
    [99, 88, 77, 66, 55]
]

print("Przed zamianą:")
for wiersz in arr:
    print(wiersz)

for i in range(3):
    temp = arr[i][0]
    arr[i][0] = arr[i][4]
    arr[i][4] = temp

print("Po zamianie:")
for wiersz in arr:
    print(wiersz)