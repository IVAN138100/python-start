boxes = [101, 102, 103]
count = int(input())
new_boxes = []

for i in range(count):
    new_boxes.append(int(input()))

boxes.extend(new_boxes)
print(boxes)
