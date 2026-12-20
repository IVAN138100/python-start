text = input("Фраза: ")

if text == "":
    print("Слов: 0")
else:
    spaces = 0
    for char in text:
        if char == " ":
            spaces += 1
    print("Слов:", spaces + 1)

