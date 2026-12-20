class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # brute force
        # n = len(nums)
        # res = 0
        # for i in range(1, n+1):
        #     for j in range(n-i+1):
        #         sub_arr = nums[j: j+i]
        #         # print(sub_arr)
        #         if sum(sub_arr) == k:
        #             res += 1
        
        # return res

        # optimal solution
        from collections import defaultdict
        curr_sum = 0
        res = 0
        prefix_count = defaultdict(int)
        prefix_count[0] = 1
        for num in nums:
            curr_sum += num
            diff = curr_sum - k
            res += prefix_count[diff]
            prefix_count[curr_sum]+=1
        
        return res
        
