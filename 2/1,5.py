numbers = [1, 2, 3, 4, 5]

numbers[0] = numbers[0] - 1
print(numbers)

numbers[len(numbers) - 1] = numbers[len(numbers) - 1] + 4
print(numbers)

numbers[len(numbers) // 2] = numbers[len(numbers) // 2] * 2
print(numbers)