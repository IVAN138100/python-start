name = input()
email = input()

if name and email:
    print("Форма заполнена")
else:
    if not name:
        print("Не заполнено: имя")
    if not email:
        print("Не заполнено: почта")
