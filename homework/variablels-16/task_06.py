n = int(input())
empty_count = 0

for i in range(n):
    amount = int(input())
    if not amount:
        empty_count += 1

print("Закончилось позиций:", empty_count)
