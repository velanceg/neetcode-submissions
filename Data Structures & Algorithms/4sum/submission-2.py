class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n-3):
            # First element dedup
            if i>0 and nums[i]==nums[i-1]:
                continue
            if nums[i] + nums[i+1] + nums[i+2] + nums[i+3] > target:
                break
            if nums[i] + nums[n-1] + nums[n-2] + nums[n-3] < target:
                continue
            for j in range(i+1, len(nums)-2):
                # Second element dedup
                if j>i+1 and nums[j]==nums[j-1]:
                    continue
                if nums[i] + nums[j] + nums[j+1] + nums[j+2] > target:
                    break
                if nums[i] + nums[j] + nums[n-1] + nums[n-2] < target:
                    continue

                l, r = j+1, len(nums)-1
                while l<r:
                    curr_sum = nums[i] + nums[j] + nums[l] + nums[r]
                    if curr_sum>target:
                        r-=1
                    elif curr_sum<target:
                        l+=1
                    else:
                        res.append([nums[i],nums[j],nums[l],nums[r]])
                        l+=1
                        r-=1
                        # Third element dedup
                        while l<r and nums[l]==nums[l-1]:
                            l+=1

        return res
        