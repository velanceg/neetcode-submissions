class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # using bucket sort strategy
        # bucket = [0] * 3
        # for num in nums:
        #     bucket[num] += 1
        
        # i = 0
        # for key, count in enumerate(bucket):
        #     while count > 0:
        #         nums[i] = key
        #         i+=1
        #         count-=1

        # Dutch flag algorithm
        l, i, r = 0, 0, len(nums)-1
        while i<=r:
            if nums[i]==0:
                nums[l], nums[i] = nums[i], nums[l]
                i+=1
                l+=1
            elif nums[i]==2:
                nums[r], nums[i] = nums[i], nums[r]
                r-=1
            else:
                i+=1
        

