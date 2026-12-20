n = int(input())
checks = []

for i in range(n):
    checks.append(int(input()))

if n == 0:
    print("Чеков нет")
else:
    print(f"Средний чек: {sum(checks) / n:.2f}")
