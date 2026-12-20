n = int(input("Число покупок: "))
total = 0

for i in range(n):
    price = int(input("Цена покупки, руб.: "))
    total += price

print("Итого:", total, "руб.")
