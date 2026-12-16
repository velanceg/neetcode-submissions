class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict
        row_set = defaultdict(set)
        col_set = defaultdict(set)
        matrix_set = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                elif board[r][c] in row_set[r] or board[r][c] in col_set[c] or board[r][c] in matrix_set[(r//3,c//3)]:
                    return False
                else:
                    row_set[r].add(board[r][c])
                    col_set[c].add(board[r][c])
                    matrix_set[(r//3,c//3)].add(board[r][c])
        
        return True


        