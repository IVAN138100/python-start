days = int(input())
min_temp = int(input())
best_day = 1

for day in range(2, days + 1):
    temp = int(input())
    if temp < min_temp:
        min_temp = temp
        best_day = day

print(f"Холоднее всего: {min_temp} (день {best_day})")
