arr1 = ["water","book","sky"]
arr2 = ["water","book","sky"]

arr3 = [True,False]
arr4 = [True,False,True]

arr5 = [5,3,1]
arr6 = [5,3,1]

def compare_arr(_arr1,_arr2):
    if len(_arr1) != len(_arr2):
        return False
    
    for i in range(len(_arr1)):
        if _arr1[i] != _arr2[i]:
            return False
    
    return True

print(compare_arr(arr1,arr2))
print(compare_arr(arr3,arr4))
print(compare_arr(arr5,arr6))