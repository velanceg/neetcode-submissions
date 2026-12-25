class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(nums)-2):
            target = -nums[i]
            seen = set()
            for j in range(i+1, len(nums)):
                rem = target-nums[j]
                if rem in seen:
                    a, b, c = nums[i], rem, nums[j]
                    if a>b:
                        a, b = b, a
                    if a>c:
                        a, c = c, a
                    if b>c:
                        b, c = c, b
                    if [a,b,c] not in res:
                        res.append([a, b, c])
                seen.add(nums[j])
        
        return res