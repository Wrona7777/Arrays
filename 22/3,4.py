array = [-15, 8, -31, 47, -2, 19]
max_num = 0
min_num = 0

for i in range(len(array)):
    if min_num > array[i]:
        min_num = array[i]
        
    if max_num < array[i]:
        max_num = array[i]

print(f"Max: {max_num}")
print(f"Min: {min_num}")