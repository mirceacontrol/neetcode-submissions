class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            l, r = 0, len(matrix[i]) - 1
            while l <= r:
                m = (l+r) // 2
                if matrix[i][r] < target:
                    break
                elif matrix[i][m] == target:
                    return True
                elif target > matrix[i][m]:
                    l = m + 1
                else:
                    r = m - 1
                    
        return False