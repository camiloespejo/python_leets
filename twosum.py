nums = [2, 7, 11, 15]
target = 9


def two_sum(nums, target):
    seen_numbers = {}

    for current_i, num in enumerate(nums):
        complement = target - num

        if complement in seen_numbers:
            return [seen_numbers[complement], current_i]

        seen_numbers[num] = current_i


print(two_sum(nums, target))
