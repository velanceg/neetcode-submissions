class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # naive solution
        # nums_set = set([num for num in nums if num>0])
        # min_val = min(nums_set) if nums_set else None
        # max_val = max(nums_set) if nums_set else None

        # if not min_val or min_val>1:
        #     return 1

        # for i in range(1, max_val+1):
        #     if i not in nums_set:
        #         return i
        
        # return max_val+1

        # optimal solution
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i]-1] != nums[i]:
                target_idx = nums[i] - 1
                nums[i], nums[target_idx] = nums[target_idx], nums[i]

        for i in range(n):
            if nums[i] != i+1:
                return i+1
        
        return n+1
