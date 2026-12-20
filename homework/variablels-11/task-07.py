n = int(input())
scores = []

for i in range(n):
    scores.append(int(input()))

top = sorted(scores, reverse=True)[:3]

print("Лучшие:", top)
print("Исходный:", scores)
