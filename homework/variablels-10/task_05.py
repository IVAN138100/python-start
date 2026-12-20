schedule = ["Математика", "Физика", "История"]
lesson = input()

draft = schedule.copy()
draft.append(lesson)

print("Основное:", schedule)
print("Черновик:", draft)
