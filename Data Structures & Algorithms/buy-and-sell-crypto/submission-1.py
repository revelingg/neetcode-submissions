class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #solve using 2 pointer since we need to compare against others 

        l,r = 0, 1 #left is buy right i sell
        maxP = 0

        while r < len(prices): #make sure we stil in index
          
            if prices[l] < prices[r]: #for the buy in the list if its greater then iterate over it
                profit = prices[r] - prices[l] #the index
                maxP = max(maxP, profit)
            else:
                l = r
            r +=1
        return maxP