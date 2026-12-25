#brute force
class Solution:
    def containsDuplicate(self, nums):
        n = len(nums)

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] == nums[j]:
                    return True

        return False

#optimized
class Solution(object):
    def containsDuplicate(self, nums):
        
        seen = set()

        for i in nums:

            if i in seen:
                return True

            seen.add(i)

        return False

#or
class Solution(object):
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))