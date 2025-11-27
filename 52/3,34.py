def identity_matrix(n):
    macierz = []

    for i in range(n):
        wiersz = []

        for j in range(n):
            if i == j:
                wiersz.append(1)
            else:
                wiersz.append(0)

        macierz.append(wiersz)
    return macierz

matrix3 = identity_matrix(3)
matrix8 = identity_matrix(8)
for i in matrix3:
    print(i)
print()
for i in matrix8:
    print(i)