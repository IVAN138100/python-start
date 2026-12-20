n = int(input())
delayed = []

for i in range(n):
    days = int(input())
    delayed.append(days > 0)

if n == 0:
    print("Доставок нет")
else:
    percent = sum(delayed) / n * 100
    print(f"Просрочено: {percent:.2f}%")
