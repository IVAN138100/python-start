n = int(input())
queue = []

for i in range(n):
    queue.append(input())

if queue:
    print("Первым обслужат:", queue[0])
else:
    print("Очередь пуста")
