class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # from collections import defaultdict
        # count = defaultdict(int)

        # max_val = 0
        # majority_ele = -1
        # for num in nums:
        #     count[num] += 1
        #     if count[num] > max_val:
        #         max_val = count[num]
        #         majority_ele = num
        
        # return majority_ele

        # Optimal O(1)
        candidate = None
        count = 0

        for num in nums:
            if count==0:
                candidate = num
            count += 1 if num == candidate else -1
        
        return candidate
