class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr = [-1] * capacity
        self.total_capacity = capacity
        self.curr_capacity = 0

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        if self.arr[i]==-1:
            self.curr_capacity += 1
        self.arr[i] = n
        # print(f"set: {self.arr}")

    def pushback(self, n: int) -> None:
        idx = self.curr_capacity
        if self.curr_capacity==self.total_capacity:
            self.resize()
        if self.arr[idx] == -1:
            self.curr_capacity += 1
        self.arr[idx] = n
        # print(f"pushback: {self.arr}")

    def popback(self) -> int:
        ele = self.arr[self.curr_capacity - 1]
        self.arr[self.curr_capacity - 1] = -1
        self.curr_capacity -= 1
        # print(f"popback: {self.arr}")
        return ele

    def resize(self) -> None:
        self.new_capacity = self.total_capacity * 2
        new_arr = [-1] * self.new_capacity

        for i in range(self.total_capacity):
            new_arr[i] = self.arr[i]
        
        self.total_capacity = self.new_capacity
        self.arr = new_arr
        # print(f"After resize: {self.arr}")

    def getSize(self) -> int:
        return self.curr_capacity 
    
    def getCapacity(self) -> int:
        return self.total_capacity
