from myArrays import *

array = [7,3,8,5,2]

print("Numbers:",*array)
print(f"Second largest number: {second_largest(array)}")
print(f"Median: {median(array)}")
print(f"Smallest and largest: {smallest_largest(array)}")
print("Numbers as string: ", end=" ")
for i in range(len(array)):
    if i+1 == len(array):
        print(str(array[i]))
    else:
        print(str(array[i])+"-", end="")
