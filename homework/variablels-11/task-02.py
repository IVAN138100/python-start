n = int(input())
queue = []

for i in range(n):
    queue.append(input())

called = queue.pop(0)

print("Вызван:", called)
print(queue)
