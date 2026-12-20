n = int(input())
names = []

for i in range(n):
    names.append(input())

for num, name in enumerate(names, start=1):
    print(f"{num}. {name}")
