exam1 = int(input("Балл за первый экзамен: ")) >= 40
exam2 = int(input("Балл за второй экзамен: ")) >= 40
exam3 = int(input("Балл за третий экзамен: ")) >= 40

print("Сдано экзаменов:", exam1 + exam2 + exam3)
print("Сессия закрыта:", exam1 and exam2 and exam3)
