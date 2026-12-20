stages = int(input())
result = 1

for i in range(stages):
    k = int(input())
    result *= k

print(f"Итого в {result} раз")
