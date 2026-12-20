scores = [int(input()), int(input()), int(input()), int(input()), int(input())]
valid = scores[1:-1]

total = 0
for score in valid:
    total += score

print(f"Итоговая оценка: {total / len(valid):.2f}")
