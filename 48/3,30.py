arr = [[0,0,0,0,0],
       [0,0,0,0,0],
       [0,0,0,0,0],
       [0,0,0,0,0],
       [0,0,0,0,0]]

def show_arr(arr):
    for i in arr:
        for j in i:
            print(j, end=" ")
        print()

for i in range(5):
    for j in range(5):
        arr[i][j] = (i+1) * (j+1)



show_arr(arr)