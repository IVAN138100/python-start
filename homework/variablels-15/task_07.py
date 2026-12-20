n = int(input())
temps = []

for i in range(n):
    temps.append(int(input()))

avg = sum(temps) / n
warmer = []

for temp in temps:
    warmer.append(temp > avg)

print("Дней теплее среднего:", sum(warmer))
