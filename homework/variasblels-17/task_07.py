count = int(input())
marks = []

for _ in range(count):
    marks.append(input())

if marks and marks[0] == "срочно":
    print("Начать со срочного")
else:
    print("Обычная очередь")
