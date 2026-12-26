class Solution(object):
    def lengthOfLongestSubstring(self, s):

        dit = {}

        longest = 0
        left = 0

        for i, c in enumerate(s):

            if c in dit and dit[c] >= left:

                left = dit[c] + 1

            dit[c] = i

            longest = max(longest, i - left + 1)

        return longest