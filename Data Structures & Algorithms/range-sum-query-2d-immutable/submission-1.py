class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.rows = len(matrix)
        self.cols = len(matrix[0])

        import copy
        self.prefix_sum = copy.deepcopy(matrix)

        #load the prefix sum
        for r in range(self.rows):
            for c in range(self.cols):
                if r==0 and c==0:
                    continue
                elif r==0:
                    self.prefix_sum[r][c] += self.prefix_sum[r][c-1]
                elif c==0:
                    self.prefix_sum[r][c] += self.prefix_sum[r-1][c]
                else:
                    self.prefix_sum[r][c] += (self.prefix_sum[r][c-1] + self.prefix_sum[r-1][c] - self.prefix_sum[r-1][c-1])


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # print(f"rows:{self.rows} cols:{self.cols}")
        # print(f"prefix_sum:{self.prefix_sum}")
        if not row1<self.rows or not row2<self.rows or not col1<self.cols or not col2<self.cols:
            return -1
        if row1==0 and col1==0:
            return self.prefix_sum[row2][col2]
        else:
            res = self.prefix_sum[row2][col2]
            res -= self.prefix_sum[row1-1][col2] if row1>0 else 0
            res -= self.prefix_sum[row2][col1-1] if col1>0 else 0
            res += self.prefix_sum[row1-1][col1-1] if row1>0 and col1>0 else 0
        
        return res


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)