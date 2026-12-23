class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        s1 = re.sub("[^A-Za-z0-9]","",s.lower())
        l, r = 0, len(s1)-1
        while l<r:
            if s1[l]!=s1[r]:
                return False
            l+=1
            r-=1

        return True 