arr1 = [1,2,3]
arr2 = [4,3,2,1]

is_smth = True

for i in arr1:
    if i not in arr2:
        is_smth = False

print(f"Jest podzbiorem?: {is_smth}")