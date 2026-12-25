#optimized
class Solution(object):
    def maxSubArray(self, nums):
        
        maximum = nums[0]
        tot = 0

        for i in nums:

            if tot < 0:
                tot = 0

            tot += i

            maximum = max(maximum, tot)
        return maximum