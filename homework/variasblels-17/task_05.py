nickname = input() or "аноним"
city = input() or "не указан"
phone = input()
email = input()

contact = phone or email or "нет контактов"

print("Ник:", nickname)
print("Город:", city)
print("Контакт:", contact)
