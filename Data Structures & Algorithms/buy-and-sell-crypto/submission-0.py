class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0,1 #left is buy and right is sell
        maxP = 0 #current max profit

        while r < len(prices):
            #is there profit 
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                maxP = max(maxP, profit)
            else:
                l = r 
            r +=1
        return maxP