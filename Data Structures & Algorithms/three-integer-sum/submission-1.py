class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # res = []
        # for i in range(len(nums)-2):
        #     target = -nums[i]
        #     seen = set()
        #     for j in range(i+1, len(nums)):
        #         rem = target-nums[j]
        #         if rem in seen:
        #             a, b, c = nums[i], rem, nums[j]
        #             if a>b:
        #                 a, b = b, a
        #             if a>c:
        #                 a, c = c, a
        #             if b>c:
        #                 b, c = c, b
        #             if [a,b,c] not in res:
        #                 res.append([a, b, c])
        #         seen.add(nums[j])
        
        # return res

        # using optimal approach
        res = []
        nums.sort()

        for i in range(len(nums)-2):
            if nums[i]>0:
                break
            if i>0 and nums[i]==nums[i-1]:
                continue
            l, r = i+1, len(nums)-1
            while l<r:
                curr_sum = nums[i] + nums[l] + nums[r]
                if curr_sum>0:
                    r-=1
                elif curr_sum<0:
                    l+=1
                else:
                    res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
        
        return res