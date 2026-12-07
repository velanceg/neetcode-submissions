class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Edge case
        if len(s) != len(t):
            return False
        
        # using sort O(nlogn)
        # return sorted(s) == sorted(t)

        # using hash with O(n)
        # from collections import defaultdict
        # count = defaultdict(int)
        # for c1, c2 in zip(s, t):
        #     count[c1] += 1
        #     count[c2] -= 1
        # return all(v==0 for v in count.values())

        # Using fixed size Array
        count = [0] * 26
        for c1, c2 in zip(s,t):
            count[ord(c1) - ord('a')] += 1
            count[ord(c2) - ord('a')] -= 1
        
        return all(v==0 for v in count)
