arr = [[-38, 19], 
       [5,40],
       [-7,11],
       [29,16]]

biggest = -10000
biggest_i = -1
biggest_j = -1

smallest = 10000
smallest_i = -1
smallest_j = -1

for i in range(len(arr)):
    for j in range(len(arr[i])):
        wartosc = arr[i][j]
        
        if wartosc > biggest:
            biggest = wartosc
            biggest_i = i+1
            biggest_j = j+1
            
        if wartosc < smallest:
            smallest = wartosc
            smallest_i = i+1
            smallest_j = j+1


print(f"Największa liczba: {biggest}")
print(f"Najmniejsza liczba: {smallest}")
print(f"Pozycja największej: {biggest_i}x{biggest_j}")
print(f"Pozycja największej: {smallest_i}x{smallest_j}")

