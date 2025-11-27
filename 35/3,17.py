numbers = (50, 20, 40, 50, 30, 50)

print("Tuple:", *numbers)
value = int(input("Value: "))

count = numbers.count(value)

print("Number of occurrences:", count)