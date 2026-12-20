n1 = int(input())
first = []
for i in range(n1):
    first.append(int(input()))

n2 = int(input())
second = []
for i in range(n2):
    second.append(int(input()))

first.extend(second)

print(first)
print("Всего:", len(first))
