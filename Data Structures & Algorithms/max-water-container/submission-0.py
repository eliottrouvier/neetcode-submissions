class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        maxaire=0
        while l<r:
            mini=min(heights[l],heights[r])
            aire=mini*(r-l)
            maxaire=max(maxaire,aire)
            if heights[l]>heights[r]:
                r-=1
            else:
                l+=1
        return(maxaire)