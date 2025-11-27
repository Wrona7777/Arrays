arr = [2, 6, 4, 9, 7]

def star(num):
    for i in range(num):
        print("*", end="")
    print()

for i in range(len(arr)):
    star(arr[i])