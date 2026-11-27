class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        n = len(prices)
        num = 0

        for i in range(1, n):
            for j in range(0, n - i):
                print(prices[j], prices[j + i])
                num = max(num, prices[j + i] - prices[j])

        return num
        
