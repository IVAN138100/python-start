n = int(input())
records = []

for i in range(n):
    records.append(input())

for item in reversed(records):
    print(item)
