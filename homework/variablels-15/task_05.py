n = int(input())
weights = []

for i in range(n):
    weights.append(float(input()))

print(f"Общий вес: {sum(weights):.2f} кг")
