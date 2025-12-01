n = int(input())
nums = []
for i in range(n):
    nums.append(input())

for i in range(1,10):
    for j in range(n):
        for k in range(n-1):
            if int(nums[k][-i:]) > int(nums[k + 1][-i:]):
                nums[k], nums [k+1] = nums[k+1], nums[k]
    print(*nums)