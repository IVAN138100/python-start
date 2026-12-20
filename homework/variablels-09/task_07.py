n = int(input())

start_time = slice(0, 5)
end_time = slice(6, 11)
room = slice(12, None)

for i in range(n):
    line = input()
    print(f"{line[room]}: начало {line[start_time]}, конец {line[end_time]}")
