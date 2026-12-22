# nums = [[1, 2, 3], [3, 2, 1]]
nums = [[1,5],[7,3],[3,5]]
richest = 0
for row in nums:
    total = 0
    for num in row:
        total += num
    if total > richest:
        richest = total
    # print(total)
print(richest)