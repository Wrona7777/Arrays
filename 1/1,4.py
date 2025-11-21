numbers = [2, 3, 7, 5, 4]

print(numbers)
print(len(numbers))
print(numbers[0])
print(numbers[1])
print(numbers[-1])
print(numbers[len(numbers) - 1])
print(numbers[0] + numbers[len(numbers) - 1])
print(numbers[len(numbers) // 2])

for value in numbers:
    print(value, end=" ")