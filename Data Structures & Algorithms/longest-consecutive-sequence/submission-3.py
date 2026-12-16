class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        print(nums)
        l, r = 0, 1
        curr_len, max_len = 1, 1
        while r<len(nums):
            if nums[r]==nums[r-1]:
                r+=1
            elif abs(nums[r] - nums[r-1]) == 1:
                curr_len+=1
                max_len = max(max_len, curr_len)
                r+=1
            else:
                max_len = max(max_len, curr_len)
                curr_len=1
                l=r
                r+=1
        
        return max_len

