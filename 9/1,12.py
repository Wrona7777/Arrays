categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

size = len(categories)
most_expensive_index = 0

for i in range(size):
    if expenses[most_expensive_index] < expenses[i]:
        most_expensive_index = i

print(categories[most_expensive_index])