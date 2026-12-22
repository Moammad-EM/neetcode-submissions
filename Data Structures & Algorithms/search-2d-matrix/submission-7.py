class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        x = len(matrix[0]) - 1
        y = len(matrix) - 1

        row = None
        l, r = 0, y
        while l <= r:
            mid = l + (r - l) // 2
            if matrix[mid][0] <= target <= matrix[mid][x]:
                row = mid
                break

            if target > matrix[mid][x]:
                l = mid + 1
    
            elif target < matrix[mid][0]:
                r = mid - 1

        if row == None:
            return False
        
        l, r = 0, x
        while l <= r:
            mid = l + (r - l) // 2
            if target == matrix[row][mid]:
                return True
            if target > matrix[row][mid]:
                l = mid + 1
            elif target < matrix[row][mid]:
                r = mid - 1

        
        return False