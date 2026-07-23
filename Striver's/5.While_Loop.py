# Given a digit d (0 to 9), find the sum of the first 50 positive integers (integers > 0) that end with digit d.
# A number ends with digit d if its last digit is d.

# Example 1
# Input: d = 1
# Output: 12300
# Explanation:
# The first 50 positive integers ending with 1 are: 1, 11, 21, 31, ..., 491
# Their sum is 12300.
# Example 2
# Input: d = 5
# Output: 12500

# Now your turn!

class Solution:
    def whileLoop(self, d: int) -> int:
        count = 0
        num = d if d != 0 else 10  
        total = 0

        while count < 50:
            total += num
            count += 1 
            num += 10

        return total

s = Solution()
print(s.whileLoop(1))  
print(s.whileLoop(5))  
