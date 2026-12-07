class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # using sets
        # unique_set = set(nums)
        # return len(unique_set) < len(nums)

        # Early Exits
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False