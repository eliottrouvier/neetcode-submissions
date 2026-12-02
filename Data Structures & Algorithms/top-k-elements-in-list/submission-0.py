class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for e in nums:
            if e in d:
                d[e]+=1
            else:
                d[e]=1
        l1=sorted([(d[e],e)for e in d])
        l2=l1[::-1]
        res=[]
        for i in range(k):
            res.append(l2[i][1])
        return(res)    