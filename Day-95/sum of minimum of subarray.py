
class Solution(object):
    def sumSubarrayMins(self, arr):

        n = len(arr)
        stack = []
        total = 0
        MOD = 10**9 + 7

        for i in range(n + 1):

            while stack and (i == n or arr[stack[-1]] > arr[i]):

                mid = stack.pop()

                left = stack[-1] if stack else -1
                right = i

                count = (mid - left) * (right - mid)

                total += arr[mid] * count

            stack.append(i)

        return total % MOD
