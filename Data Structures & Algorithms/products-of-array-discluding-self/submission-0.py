class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        if nums.count(0)>=2:
            return([0]*n)
        if nums.count(0)==1:
            v=list(enumerate(nums))
            t=nums.index(0)
            p=1
            for e in nums:
                if e!=0:
                    p=p*e
            l1=[0]*n
            l1[t]=p
            return(l1)
        else:
            p=1
            for e in nums:
                p=p*e
            return([p//e for e in nums ])
            