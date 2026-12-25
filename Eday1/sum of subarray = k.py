class Solution(object):
    def subarraySum(self, nums, k):
        
        dit = {0: 1}
        prefix = 0
        count = 0

        for n in nums:

            prefix += n

            if prefix - k in dit:

                count += dit[prefix - k]

            dit[prefix] = dit.get(prefix, 0) + 1

        return count
