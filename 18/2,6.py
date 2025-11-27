matrix = [
   [0,0,0],
   [0,0,0],
   [0,0,0]
]

for i in range(3):
    matrix[i][i] = 1

for row in matrix:
    for value in row:
        print(value, end=" ")
    print() 