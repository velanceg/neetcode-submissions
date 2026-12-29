class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import defaultdict
        s1_count = defaultdict(int)
        s2_count = defaultdict(int)

        if len(s1)>len(s2):
            return False
        
        for i in range(len(s1)):
            s1_count[s1[i]]+=1
            s2_count[s2[i]]+=1
        
        if s1_count == s2_count:
            return True

        l, r = 0, len(s1)
        
        while r<len(s2):
            s2_count[s2[r]]+=1
            if r-l+1 > len(s1):
                s2_count[s2[l]]-=1
                if s2_count[s2[l]]==0:
                    del s2_count[s2[l]]
                l+=1
            if r-l+1==len(s1) and s1_count == s2_count:
                return True
            r+=1
        
        return False
