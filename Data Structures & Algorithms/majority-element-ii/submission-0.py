class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq_count = Counter(nums)
        res = []
        n = len(nums)
        for num, count in freq_count.items():
            if count>(n//3):
                res.append(num)
        return res