class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        sorted_strs = defaultdict(list)

        for s in strs:
            sorted_s = "".join(sorted(s))
            sorted_strs[sorted_s].append(s)
        
        return [v for v in sorted_strs.values()]