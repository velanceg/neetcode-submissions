class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # use 2 pointer strategy
        left = 0
        for right in range(len(nums)):
            if nums[right] == val:
                right += 1
                continue
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right += 1
        
        return left