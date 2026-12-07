class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # using sort O(nlogn)
        # return sorted(s) == sorted(t)

        # using hash with O(n)
        if len(s) != len(t):
            return False
        
        from collections import defaultdict
        count = defaultdict(int)
        for c1, c2 in zip(s, t):
            count[c1] += 1
            count[c2] -= 1
        return all(v==0 for v in count.values())

        

