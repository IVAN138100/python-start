n = int(input())

first = []
for i in range(n):
    first.append(input())

second = []
for i in range(n):
    second.append(input())

if first == second:
    print("Заказы совпадают")
else:
    print("Заказы разные")
