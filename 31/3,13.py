def occurs(number, array):
    for x in array:
        if x == number:
            return True
    return False

numbers = [15, 38, 7, 23, 14]

n = int(input("Number: "))

print(f"Array: {numbers}")

if occurs(n, numbers):
    print(f"Result: number {n} appears in the array")
else:
    print(f"Result: number {n} does not appear in the array")
