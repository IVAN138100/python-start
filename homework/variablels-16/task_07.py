n = int(input())
answers = []

for i in range(n):
    answers.append(input())

for num, answer in enumerate(answers, start=1):
    if answer:
        print(f"Первый ответ: №{num}, {answer}")
        break
else:
    print("Все ответы пустые")
