class Solution(object):
    def subArrayRanges(self, nums):

        n = len(nums)
        
        def maximum(nums):

            total = 0
            stack = []

            for i in range(n + 1):

                while stack and (i == n or nums[stack[-1]] < nums[i]):

                    mid = stack.pop()

                    left = mid - (stack[-1] if stack else -1)
                    right = i - mid

                    total += nums[mid] * right * left

                stack.append(i) if i < n else None

            return total

        def minimum(nums):

            total = 0
            stack = []

            for i in range(n + 1):

                while stack and (i == n or nums[stack[-1]] > nums[i]):

                    mid = stack.pop()

                    left = mid - (stack[-1] if stack else -1)
                    right = i - mid

                    total += nums[mid] * right * left

                stack.append(i) if i < n else None

            return total

        return maximum(nums) - minimum(nums)