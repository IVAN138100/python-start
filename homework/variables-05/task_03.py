n = int(input())
count = 0

for i in range(n):
    grade = int(input())
    if grade == 5:
        count += 1

print("Пятёрок:", count)
