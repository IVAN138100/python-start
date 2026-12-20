n = int(input())
total = 0

for i in range(n):
    price = int(input())
    if price % 2 == 0:
        total += price

print("Сумма чётных:", total)
