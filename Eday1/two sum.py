class Solution(object):
    def twoSum(self, nums, target):
        
        dit = {}

        for i,n in enumerate(nums):

            needed = target - n

            if needed in dit:

                return (i, dit[needed])

            dit[n] = i

        return False