class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ss,st=sorted(s),sorted(t)
        return(ss==st)