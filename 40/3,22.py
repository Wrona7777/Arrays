import random

arr = [1,2,3,4,5,6,7,8,9,10]

def rand_element(_arr):
    element = random.randint(0,len(_arr)-1)
    print(_arr[element])

rand_element(arr)
rand_element(arr)
rand_element(arr)