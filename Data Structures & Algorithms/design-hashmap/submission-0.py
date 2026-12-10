class MyHashMap:

    def __init__(self):
        self.size = 10009
        self.bucket = [-1] * self.size

    def hash(self, key):
        return key % self.size

    def put(self, key: int, value: int) -> None:
        hash_idx = self.hash(key)
        while self.bucket[hash_idx] != -1 and self.bucket[hash_idx][0]!=key:
            hash_idx += 1
            hash_idx %= self.size
        self.bucket[hash_idx] = (key, value)

    def get(self, key: int) -> int:
        hash_idx = self.hash(key)
        while self.bucket[hash_idx]!= -1 and self.bucket[hash_idx][0]!=key:
            hash_idx += 1
            hash_idx %= self.size
        return -1 if self.bucket[hash_idx]==-1 else  self.bucket[hash_idx][1]

    def remove(self, key: int) -> None:
        hash_idx = self.hash(key)
        while self.bucket[hash_idx]!= -1 and self.bucket[hash_idx][0]!=key:
            hash_idx += 1
            hash_idx %= self.size
        self.bucket[hash_idx] = -1

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)