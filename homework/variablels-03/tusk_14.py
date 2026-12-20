n = int(input("Число показаний: "))
first = int(input("Показание, °C: "))

minimum = first
total = first

for i in range(n - 1):
    temp = int(input("Показание, °C: "))
    total += temp
    if temp < minimum:
        minimum = temp

print("Минимум:", minimum)
print(f"Среднее: {total / n:.2f}")
