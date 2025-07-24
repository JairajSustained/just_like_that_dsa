l = [7, 1, 5, 3, 6, 4]
smallest_value = 0
for i in range(len(l)):
    if l[i] < l[smallest_value]:
        smallest_value = i
# print(l[smallest_value])

# * Get largest value
largest_value = smallest_value+2
for i in range(smallest_value + 2, len(l)):
    if l[i] > l[largest_value]:
        largest_value = i

result = 0
if l[largest_value] - l[smallest_value] <= 0:
    print(0)
else:
    print(l[largest_value] - l[smallest_value])
