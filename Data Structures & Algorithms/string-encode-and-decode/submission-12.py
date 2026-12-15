class Solution:
    
    def encode(self, strs: List[str]) -> str:
        return "".join([f"{len(s)}#{s}" for s in strs])

    def decode(self, s: str) -> List[str]:
        n = len(s)
        i = 0
        res = []
        while i<n:
            j = s.find('#', i)
            str_len = int(s[i:j])
            idx = j+1
            next_i = idx + str_len
            res.append(s[idx:next_i])
            i = next_i        
        return res
        
