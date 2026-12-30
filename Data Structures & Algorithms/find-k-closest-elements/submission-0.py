class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        dq = deque()
        for i in range(len(arr)):
            if len(dq)<k:
                dq.append(arr[i])
            elif len(dq)>=k and abs(arr[i]-x)<abs(dq[0]-x):
                dq.popleft()
                dq.append(arr[i])
        
        return list(dq)

