class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k%n
        idx_map = {}
        for i in range(n):
            idx_map[(i+k)%n] = nums[i]
        
        # print(idx_map)
        for idx, val in idx_map.items():
            nums[idx] = val
        
        