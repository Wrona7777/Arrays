arr = [10,9,8,3,4,2,1,11,30,23]

for i in arr:
    if i % 2 ==1:
        arr.remove(i)
        arr.append(i)

print(arr)