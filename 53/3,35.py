macierz1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

macierz2 = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 0]
]

macierz3 = [
    [5, 6, 7, 8]
]

def transposition(macierz):
    rows = len(macierz)
    columns = len(macierz[0])

    transpositioned = []

    for i in range(columns):
        new_row = []
        for j in range(rows):
            new_row.append(macierz[j][i])
        transpositioned.append(new_row)
    return transpositioned

t_macierz1 = transposition(macierz1)
for i in t_macierz1:
    print(i)
print()
t_macierz2 = transposition(macierz2)
for i in t_macierz2:
    print(i)
print()
t_macierz3 = transposition(macierz3)
for i in t_macierz3:
    print(i)