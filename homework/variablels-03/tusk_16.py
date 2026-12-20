 n = int(input("Натуральное число: "))
total = 0

for i in range(1, n):
    if n % i == 0:
        total += i

if total == n:
    print("Совершенное")
else:
    print("Не совершенное")
