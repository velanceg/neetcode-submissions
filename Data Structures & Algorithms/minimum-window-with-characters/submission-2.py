class Solution:
    def minWindow(self, s: str, t: str) -> str:
        from collections import defaultdict
        count_t = Counter(t)
        count_s = defaultdict(int)
        required = len(count_t)
        min_window = float("inf")
        matches = 0
        l, r = 0, 0
        best_l, best_r = -1, -1
        res = ""

        while r<len(s):
            if s[r] not in count_t:
                r+=1
                continue
            
            count_s[s[r]]+=1
            if count_s[s[r]]==count_t[s[r]]:
                matches+=1

            while matches==required:
                if r-l+1 < min_window:
                    best_l, best_r = l, r
                    min_window = r-l+1
                
                if s[l] in count_t:
                    count_s[s[l]]-=1
                    if count_s[s[l]]<count_t[s[l]]:
                        matches-=1
                l+=1
            
            r+=1
        
        return "" if best_l==-1 else s[best_l:best_r+1]
            
