class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums_set = set([num for num in nums if num>0])
        min_val = min(nums_set) if nums_set else None
        max_val = max(nums_set) if nums_set else None

        if not min_val or min_val>1:
            return 1

        for i in range(1, max_val+1):
            if i not in nums_set:
                return i
        
        return max_val+1
