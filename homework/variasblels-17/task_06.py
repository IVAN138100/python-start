count = int(input())
numbers = []

for _ in range(count):
    numbers.append(int(input()))

first_negative = None

for number in numbers:
    if number < 0:
        first_negative = number
        break

if first_negative is None:
    print("Отрицательных нет")
else:
    print("Первое отрицательное:", first_negative)
