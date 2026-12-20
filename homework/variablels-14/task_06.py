n = int(input())
stops = []

for i in range(n):
    stops.append(input())

print(*stops, sep=" - ")
print(*reversed(stops), sep=" - ")
