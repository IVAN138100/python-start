k1 = input("Касса 1 открыта (да/нет): ") == "да"
k2 = input("Касса 2 открыта (да/нет): ") == "да"
k3 = input("Касса 3 открыта (да/нет): ") == "да"

print((k1 and not k2 and not k3) or (not k1 and k2 and not k3) or (not k1 and not k2 and k3))
