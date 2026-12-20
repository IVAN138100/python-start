cart = []
item = input()

while item != "конец":
    cart.append(item)
    item = input()

print(cart)
cart.clear()
print(cart)
