n = int(input())
grades = []

for i in range(n):
    grades.append(int(input()))

print("Троек:", grades.count(3))
