balance = int(input())
n = int(input())
operations = []

for i in range(n):
    operations.append(int(input()))

print("Баланс:", sum(operations, balance))
