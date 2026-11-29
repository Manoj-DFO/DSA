class Solution:
    def numSubarraysWithSum(self, nums, goal):

        def atmost(goal):

            if goal < 0:
                return 0
                
            left = 0
            count = 0
            tot = 0

            for i in range(len(nums)):

                tot += nums[i]

                while tot > goal:

                    tot -= nums[left]
                    left += 1

                count += i - left + 1

            return count

        return atmost(goal) - atmost(goal - 1)