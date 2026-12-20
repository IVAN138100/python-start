n = int(input())
items = []

for i in range(n):
    items.append(int(input()))

found = False

for num, amount in enumerate(items, start=1):
    if amount == 0:
        print(num)
        found = True

if not found:
    print("Пустых позиций нет")
