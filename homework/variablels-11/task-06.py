n = int(input())
items = []

for i in range(n):
    items.append(input())

target = input()
print("Позиция:", items.index(target) + 1)
