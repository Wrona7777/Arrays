arr = [10,8,9,11,3,9,30,1,2,3]

granica = int(input("Podaj liczne graniczną: "))

is_bigger = 0
for liczba in arr:
    if liczba > granica:
        is_bigger +=1

print(f"Jest {is_bigger} liczb większych od {granica}")