class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])
        low, high = 0, ROWS * COLS - 1

        while low <= high:
            mid = low + (high - low) // 2
            row = mid // COLS
            col = mid % COLS
            if matrix[row][col] < target:
                low = mid + 1
            elif matrix[row][col] > target:
                high = mid - 1
            else:
                return True
        return False
        



