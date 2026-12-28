class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        from collections import defaultdict
        nums_freq = defaultdict(int)
        n = len(nums)
        
        if not nums and n<2:
            return False

        l = r = 0
        while r<n:
            # remove older element
            if r-l>k:
                nums_freq[nums[l]]-=1
                l+=1
            
            # add right
            nums_freq[nums[r]] += 1
            if l!=r and nums_freq[nums[r]]>1:
                return True
            r+=1
        
        return False
            

