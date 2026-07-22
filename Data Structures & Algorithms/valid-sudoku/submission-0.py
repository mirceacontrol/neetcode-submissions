class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        x, y = 0, 2
        for i in range(9):
            d = {}
            f = {}
            s = {}
            r = i // 3 * 3
            for j in range(9):
                c = j % 3 + i * 3 % 9
                if j % 3 == 0 and j != 0:
                    r += 1
                if board[i][j] != '.':
                    f[int(board[i][j])] = 1 + f.get(int(board[i][j]), 0)
                    if f[int(board[i][j])] > 1:
                        return False
                if board[j][i] != '.':    
                    d[int(board[j][i])] = 1 + d.get(int(board[j][i]), 0)
                    if d[int(board[j][i])] > 1:
                        return False
                if board[r][c] != '.':    
                    s[int(board[r][c])] = 1 + s.get(int(board[r][c]), 0)
                    if s[int(board[r][c])] > 1:
                        return False
        return True