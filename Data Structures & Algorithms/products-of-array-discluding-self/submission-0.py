class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_prefix_sum = [1] * len(nums)
        right_prefix_sum = [1] * len(nums)

        for i in range(1, len(nums)):
            left_prefix_sum[i] = left_prefix_sum[i-1] * nums[i-1]
        
        # print(left_prefix_sum)

        for j in range(len(nums)-2, -1, -1):
            right_prefix_sum[j] = right_prefix_sum[j+1] * nums[j+1]
        # print(right_prefix_sum)

        res = []
        for i in range(len(nums)):
            res.append(left_prefix_sum[i] * right_prefix_sum[i])
        
        # print(res)
        return res