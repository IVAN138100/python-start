price1 = int(input("Цена первого товара, руб.: "))
price2 = int(input("Цена второго товара, руб.: "))

print((price1 > 1000 and price2 <= 1000) or (price1 <= 1000 and price2 > 1000))
