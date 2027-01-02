class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        
        stack = []
        dit = {}

        for i in nums2:

            while stack and stack[-1] < i:

                lower = stack.pop()
                dit[lower] = i

            stack.append(i)

        result = []

        for i in nums1:

            result.append(dit.get(i,-1))

        return result