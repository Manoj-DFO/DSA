class Solution(object):
    def minSubArrayLen(self, target, nums):
        left = tot = 0
        min_len = float('inf')

        for i in range(len(nums)):

            tot += nums[i]

            while tot >= target:

                min_len = min(min_len, i - left + 1)
                tot -= nums[left]
                left += 1

        if min_len == float('inf'):
                return 0

        return min_len