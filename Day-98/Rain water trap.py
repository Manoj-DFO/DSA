class Solution(object):
    def trap(self, height):
        
        left = total = 0
        right = len(height) - 1
        left_min = right_min = 0

        while left < right:

            if height[left] < height[right]:

                if left_min < height[left]:

                    left_min = height[left]

                else:

                    total += left_min - height[left]

                left += 1

            else:

                if right_min < height[right]:

                    right_min = height[right]

                else:

                    total += right_min - height[right]

                right -= 1
                
        return total