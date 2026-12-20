count = int(input())
prices = []

for i in range(count):
    prices.append(int(input()))

new_price = int(input())

pos = 0
while pos < len(prices) and prices[pos] < new_price:
    pos += 1

prices.insert(pos, new_price)
print(prices)
