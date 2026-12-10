class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m=prices[0]
        p=0
        for i in range(len(prices)):
            if prices[i]<m:
                m=min(prices[i],m)
            if prices[i]-m>p:
                p=prices[i]-m
        return(p)