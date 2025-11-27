apple_arr = "An apple a day keeps the doctor away"

def func1(_arr):
    num = 1 #pierwsze słowo nie ma przed sobą spacji
    for i in apple_arr:
        if i == " ":
            num += 1
    return num

def func2(_arr):
    table = _arr.split()
    sorted_table = sorted(table, key=len, reverse=True)
    return sorted_table

def func3(_arr):
    table = _arr.split()
    sorted_table = sorted(table)
    return sorted_table
        

print(f"Number of words: {func1(apple_arr)}")
print(f"Posortowana tablica: {func2(apple_arr)}")
print(f"Alfabetycznie posortowane: {func3(apple_arr)}")