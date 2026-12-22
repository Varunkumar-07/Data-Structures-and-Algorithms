# nums = [1,2,1]
# nums = (nums + nums)
# print(nums)

nums = [1,2,1]
result = []
for i in range(2):
    for num in nums:
        result.append(num)
print(result)