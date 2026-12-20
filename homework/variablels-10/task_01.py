items = []
product = input()

while product != "хватит":
    items.append(product)
    product = input()

print(items)
print("Товаров:", len(items))
