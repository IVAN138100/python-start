steps = int(input("Шаги за день (0 — конец): "))
total = 0

while steps != 0:
    total += steps
    steps = int(input("Шаги за день (0 — конец): "))

print("Всего шагов:", total)
