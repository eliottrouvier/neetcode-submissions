class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]
        l=sorted(nums)
        for i in range(len(l)-2):
            left,r=i+1,len(l)-1
            while left<r:
                tot=l[i]+l[left]+l[r]
                if tot>0:
                    r-=1
                elif tot<0:
                    left+=1
                else:
                    triplet=[l[i],l[left],l[r]]
                    if triplet not in res:
                        res.append(triplet)
                    left+=1
                    r-=1
        return(res)