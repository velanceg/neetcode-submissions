class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Linear Approach
        # arr_len = len(nums)
        # res = [0] * (2 * arr_len)
        # for i in range(arr_len):
        #     res[i] = nums[i]
        #     res[i + arr_len] = nums[i]
        # return res
        
        # Built in approach
        return nums * 2

        