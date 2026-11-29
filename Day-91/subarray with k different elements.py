class Solution(object):
    def subarraysWithKDistinct(self, nums, k):
        

        def sub(nums, k):

            dit = {}
            count = 0
            left = 0

            for i in range(len(nums)):

                dit[nums[i]] = dit.get(nums[i], 0) + 1

                while len(dit) > k:

                    dit[nums[left]] -= 1

                    if dit[nums[left]] == 0:
                        del dit[nums[left]]

                    left += 1
                    
                count += i - left + 1

            return count
        
        return sub(nums, k) - sub(nums, k - 1)