from collections import defaultdict
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = {ch:set() for word in words for ch in word}
        indegree = {ch:0 for ch in graph}

        for i in range(len(words)-1):
            w1, w2 = words[i], words[i+1]
            print(w1, w2)
            minLen = min(len(w1),len(w2))
            if len(w1)>len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            
            for j in range(minLen):
                if w1[j]!=w2[j]:
                    if w2[j] not in graph[w1[j]]:
                        graph[w1[j]].add(w2[j])
                        indegree[w2[j]]+=1
                    break
            
        queue = deque([char for char in indegree if indegree[char]==0])
        res = ""

        while queue:
            ch = queue.popleft()
            res+=ch
            for adjacent in graph[ch]:
                indegree[adjacent]-=1
                if indegree[adjacent]==0:
                    queue.append(adjacent)
        
        if len(res)!=len(indegree):
            return ""

        return res



