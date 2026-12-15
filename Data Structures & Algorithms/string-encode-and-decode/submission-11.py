class Solution:
    def extract_num(self, s: str, idx: int):
        num = ""
        while idx < len(s):
            if s[idx] != "\x01":
                num += s[idx]
                idx += 1
            else:
                break

        return int(num), idx+1 

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += (str(len(s)) + "\x01" + s)
        # print(encoded_str)
        return encoded_str

    def decode(self, s: str) -> List[str]:
        n = len(s)
        i = 0
        res = []
        while i<n:
            if s[i].isdigit():
                str_len, idx = self.extract_num(s, i)
                next_i = idx + str_len
                res.append(s[idx:next_i])
                i = next_i
            else:
                break
        
        # print(res)
        return res
        
