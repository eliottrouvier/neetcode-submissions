class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=[e for e in nums]
        for i in range(len(nums)):
            ans.append(nums[i])
        return(ans)