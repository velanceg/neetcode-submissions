class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        import heapq
        count_dict = Counter(nums)
        heap = []
        for num, count in count_dict.items():
            heapq.heappush(heap, (-count, num))
        
        result = []
        while heap and k>0:
            neg_count, num = heapq.heappop(heap)
            result.append(num)
            k-=1
        
        return result
        