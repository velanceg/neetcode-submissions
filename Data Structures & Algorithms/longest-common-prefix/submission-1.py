class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # from collections import defaultdict
        # char_count = defaultdict(int)

        # # Add char count for all str
        # for s in strs:
        #     for idx, ch in enumerate(s):
        #         char_count[(idx,ch)] += 1
        
        # # Find the longest common prefix
        # res = ""
        # for idx, ch in enumerate(strs[0]):
        #     if (idx,ch) in char_count and char_count[(idx,ch)] == len(strs):
        #         res += ch
        #     else:
        #         break
        
        # return res

        # Optimal approach
        if not strs:
            return ""
        
        for i in range(len(strs[0])):
            for s in strs[1:]:
                if i == len(s) or s[i] != strs[0][i]:
                    return strs[0][:i]

        return strs[0] 


