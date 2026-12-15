class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        import heapq
        count_dict = Counter(nums)
        
        # # heap solution
        # heap = []
        # for num, count in count_dict.items():
        #     heapq.heappush(heap, (-count, num))
        
        # result = []
        # while heap and k>0:
        #     neg_count, num = heapq.heappop(heap)
        #     result.append(num)
        #     k-=1
        
        # return result

        # use bucket sort
        freq = [[] for _ in range(len(nums)+1)]
        for num, count in count_dict.items():
            freq[count].append(num)
        
        result = []
        for i in range(len(nums), -1, -1):
            for num in freq[i]:
                result.append(num)
                if len(result)==k:
                    return result
        