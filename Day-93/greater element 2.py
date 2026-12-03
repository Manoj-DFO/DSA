class Solution(object):
    def nextGreaterElements(self, nums):
        
        n = len(nums)
        stack = []
        result = [-1]*n

        for i in range(2 * n - 1, - 1, -1):

            idx = i % n

            while stack and stack[-1] <= nums[idx]:
                stack.pop()
            
            if i < n and stack:
                result[idx] = stack[-1]

            stack.append(nums[idx])

        return result