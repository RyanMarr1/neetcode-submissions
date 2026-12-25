class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        lo = 0
        hi = rows - 1

        while lo < hi:
            mid = (hi + lo) // 2
            if target > matrix[mid][-1]:
                lo = mid + 1
            elif target < matrix[mid][0]:
                hi = mid - 1
            else:
                break
        mid = (hi + lo) // 2
        if target > matrix[mid][-1] or target < matrix[mid][0]:
            return False
        l = 0
        h = cols - 1
        while l <= h:
            m = l + (h - l) // 2
            print(f"l = {l} h = {h} mid = {mid} m = {m}")
            if matrix[mid][m] == target:
                return True
            elif target < matrix[mid][m]:
                h = m - 1
            else:
                l = m + 1
        return False
            
        



