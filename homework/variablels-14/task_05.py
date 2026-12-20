n = int(input())
paid = []

for i in range(n):
    status = input()
    paid.append(status == "да")

if n == 0:
    print("Заказов нет")
elif all(paid):
    print("Все оплачены")
else:
    print("Есть неоплаченные")
