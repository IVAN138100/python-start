n = int(input())
names = []
grades = []

for i in range(n):
    names.append(input())

for i in range(n):
    grades.append(int(input()))

for name, grade in zip(names, grades):
    print(f"{name}: {grade}")
