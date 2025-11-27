arr = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]

longest_name = arr[0]

for i in range(len(arr)):
    if len(longest_name) < len(arr[i]):
        longest_name = arr[i]

print(f"Longest name: {longest_name}")

