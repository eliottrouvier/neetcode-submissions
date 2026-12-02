class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for mot in strs:
            k=tuple(sorted(mot))
            if k not in d:
                d[k]=[]
            d[k].append(mot)
        return(list(d.values()))