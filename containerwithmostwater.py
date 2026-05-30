height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
max_area = 0
for ix in range(len(height)):
    next = ix + 1
    for index, val in enumerate(height[next:]):
        minval = min(height[ix], val)
        current_area = minval * abs(ix - (index + next))
        if current_area > max_area:
            max_area = current_area

print(max_area)
