array = [34,7,19,4,21,8]
number = 0
i = 0

while i < len(array):
    if array[i] % 2 ==0:
        number += 1
    i+=1

print(f"Jest {number} even liczb")