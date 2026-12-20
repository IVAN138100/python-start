n = int(input())
items = []

for i in range(n):
    items.append(input())

del items[-1]
print(items)
