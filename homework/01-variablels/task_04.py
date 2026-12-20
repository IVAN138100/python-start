paid = input("Заказ оплачен (да/нет): ") == "да"
in_stock = input("Товар есть (да/нет): ") == "да"
address = input("Адрес указан (да/нет): ") == "да"

print("Можно отправлять:", paid and in_stock and address)
print("Позвонить покупателю:", paid and not address)
