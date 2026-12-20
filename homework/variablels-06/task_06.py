sales = [int(input()), int(input()), int(input()), int(input()), int(input()), int(input())]
count = 0

for i in range(1, len(sales)):
    if sales[i] > sales[i - 1]:
        count += 1

print("Дней роста:", count)
