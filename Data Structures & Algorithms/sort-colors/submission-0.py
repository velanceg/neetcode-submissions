class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # using bucket sort strategy
        bucket = [0] * 3
        for num in nums:
            bucket[num] += 1
        
        i = 0
        for key, count in enumerate(bucket):
            while count > 0:
                nums[i] = key
                i+=1
                count-=1
        

