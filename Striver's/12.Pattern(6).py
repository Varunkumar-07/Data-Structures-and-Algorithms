# Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:
# 12345
# 1234
# 123
# 12
# 1
# Print the pattern in the function given to you.
# Example 1
# Input: n = 4
# Output:
# 1234
# 123
# 12
# 1
# Example 2
# Input: n = 2
# Output:
# 12
# 1


class Solution:
    def pattern6(self, n):
        for i in range(n,0,-1):
            for j in range(1,i+1):
                print(j, end="")
            print()

s=Solution()
s.pattern6(5)
