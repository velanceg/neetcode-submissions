class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        nums_set = set()
        n = len(nums)
        
        if not nums or n<2:
            return False

        l = r = 0
        while r<n:
            # remove older element
            if r-l>k:
                nums_set.remove(nums[l])
                l+=1
            
            # add right
            if l!=r and nums[r] in nums_set:
                return True

            nums_set.add(nums[r])
            r+=1
        
        return False
            

