class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # using sort
        return sorted(s) == sorted(t)