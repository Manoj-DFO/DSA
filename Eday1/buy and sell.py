#brute force
class Solution(object):
    def maxProfit(self, prices):
        max_profit = 0

        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                profit = prices[j] - prices[i]

                if profit > max_profit:
                    max_profit = profit

        return max_profit
    
#optimzed
class Solution(object):
    def maxProfit(self, prices):
        
        profit = 0
        buy = prices[0]

        for i in range(1, len(prices)):

            if prices[i] < buy:
                buy = prices[i]

            elif prices[i] - buy > profit:
                profit = prices[i] - buy

        return profit

    #or most
class Solution(object):
    def maxProfit(self, prices):

        if len(prices) == 1:
            return 0

        buy = prices[0]
        sell = prices[0]
        profit = 0

        for i in prices:

            if i < buy:
                buy = i
                sell = i

            if sell < i:
                sell = i
                profit = max(profit, sell - buy)

        return profit