class MyHashMap:

    def __init__(self):
        self.size = 1009
        self.bucket = [[] for i in range(self.size)]

    def hash(self, key):
        return key % self.size

    def put(self, key: int, value: int) -> None:
        hash_idx = self.hash(key)
        for pair in self.bucket[hash_idx]:
            if pair[0]==key:
                pair[1] = value
                return
        self.bucket[hash_idx].append([key, value])

    def get(self, key: int) -> int:
        hash_idx = self.hash(key)
        for pair in self.bucket[hash_idx]:
            if pair[0]==key:
                return pair[1]
        return -1

    def remove(self, key: int) -> None:
        hash_idx = self.hash(key)
        for i, pair in enumerate(self.bucket[hash_idx]):
            if pair[0] == key:
                self.bucket[hash_idx].pop(i)
                return

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)