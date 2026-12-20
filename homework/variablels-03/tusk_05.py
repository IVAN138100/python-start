attempts = 0

while attempts < 3:
    pin = input("PIN-код: ")
    if pin == "4821":
        print("Доступ разрешён")
        break
    attempts += 1
else:
    print("Карта заблокирована")
