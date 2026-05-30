import math

nums1 = [1, 2]
nums2 = [3, 4]

merged = nums1 + nums2
merged.sort()
median = 0
merged_len = len(merged)
if merged_len % 2 == 0:
    starting = int(merged_len / 2)
    previous = starting - 1
    median = (merged[starting] + merged[previous]) / 2
else:
    pos = math.ceil(merged_len / 2)
    median = merged[pos - 1]

print(merged)
print(median)
