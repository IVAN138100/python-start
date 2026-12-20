n = int(input())
hot_days = []

for i in range(n):
    temp = int(input())
    hot_days.append(temp > 30)

if any(hot_days):
    print("Жара была")
else:
    print("Жары не было")
