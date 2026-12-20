ticket = input()

train = slice(0, 4)
car_class = slice(4, 5)
car_number = slice(5, 7)
seat = slice(7, 8)

print(f"Поезд {ticket[train]}, вагон {ticket[car_number]}, класс {ticket[car_class]}, место {ticket[seat]}")
