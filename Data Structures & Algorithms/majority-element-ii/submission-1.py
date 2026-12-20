class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # naive solution
        # freq_count = Counter(nums)
        # res = []
        # n = len(nums)
        # for num, count in freq_count.items():
        #     if count>(n//3):
        #         res.append(num)
        # return res

        # use optimal O(1) Space
        from collections import defaultdict
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
            if len(count)<=2:
                continue
            new_count = defaultdict(int)
            for n, c in count.items():
                if c>1:
                    new_count[n] = count[n] - 1
            count = new_count
        
        return [c for c in count if nums.count(c) > len(nums)//3]