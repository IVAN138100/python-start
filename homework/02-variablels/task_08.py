limit = int(input("Разрешённая скорость, км/ч: "))
speed = int(input("Фактическая скорость, км/ч: "))

diff = speed - limit

if diff <= 20:
    fine = 0
elif diff <= 40:
    fine = 750
elif diff <= 60:
    fine = 1500
elif diff <= 80:
    fine = 2500
else:
    fine = 5000

print("Штраф:", fine, "руб.")
