days = input()

every_second = slice(None, None, 2)
reversed_days = slice(None, None, -1)

print("Через день:", days[every_second])
print("С конца:", days[reversed_days])
