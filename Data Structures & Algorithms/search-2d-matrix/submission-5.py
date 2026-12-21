class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix[0]) - 1
        row = None
        for i in range(len(matrix)):
            if target > matrix[i][n]:
                if i < len(matrix) - 1:
                    continue
                else:
                    return False

            row = i
            break
        
        l, r = 0, n
        while l <= r:
            mid = l + (r - l) // 2
            if target == matrix[row][mid]:
                return True
            if target > matrix[row][mid]:
                l = mid + 1
            elif target < matrix[row][mid]:
                r = mid - 1

        
        return False