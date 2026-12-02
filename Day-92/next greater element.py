class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        
        dit = {}
        stack = []

        for i in nums2:

            while stack and i > stack[-1]:
                lower = stack.pop()
                dit[lower] = i

            stack.append(i)

        result = []

        for i in nums1:

            result.append(dit.get(i, -1))

        return result