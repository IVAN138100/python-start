n = int(input())
answers = []

for i in range(n):
    answers.append(input())

removed = answers.pop()

print("Убран:", removed)
print(answers)
