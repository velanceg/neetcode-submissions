class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # using sort O(nlogn)
        # return sorted(s) == sorted(t)

        # using hash with O(n)
        if len(s) != len(t):
            return False
        
        from collections import defaultdict
        str1_char_dict = defaultdict(int)
        for char in s:
            str1_char_dict[char] += 1
        
        str2_char_dict = defaultdict(int)
        for char in t:
            str2_char_dict[char] += 1
        
        for char in str1_char_dict.keys():
            if char not in str2_char_dict or str1_char_dict[char] != str2_char_dict[char]:
                return False
        
        return True

        

