n = int(input())
fives = []

for i in range(n):
    grade = int(input())
    fives.append(grade == 5)

print("Пятёрок:", sum(fives))
