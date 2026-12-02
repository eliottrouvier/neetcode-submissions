class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d={}
        for e in nums:
            if e in d:
                d[e]+=1
            else:
                d[e]=1
            if d[e]>=2:
                return(True)
        return(False)