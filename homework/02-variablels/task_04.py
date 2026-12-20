start = int(input("Начало интервала, ч: "))
end = int(input("Конец интервала, ч: "))
courier = int(input("Курьер приехал, ч: "))

if start <= courier <= end:
    print("Вовремя")
elif courier < start:
    print("Раньше интервала")
else:
    print("Опоздание на", courier - end, "ч")
