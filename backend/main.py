nums = [1, 3, 6, 3, 7]
target = nums[0]
for i in nums:
    if i > target:
        target = i

print(target)

