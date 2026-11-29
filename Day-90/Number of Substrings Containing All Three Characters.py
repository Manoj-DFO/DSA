class Solution(object):
    def numberOfSubstrings(self, s):
        
        lt = [0, 0, 0]
        left = 0
        ans = 0

        for i in range(len(s)):

            lt[ord(s[i]) - ord('a')] += 1
            
            while lt[0] > 0 and lt[1] > 0 and lt[2] > 0:

                ans += len(s) - i
                lt[ord(s[left]) - ord('a')] -= 1
                left += 1

        return ans
