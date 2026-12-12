class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        left = matrix[0][0]
        right = matrix[-1][-1]

        while left <= right:
            mid = left + (right - left)//2
            if self.count(matrix, mid) >= k:
                right = mid - 1
            else:
                left = mid + 1
        return left
    
    def count(self, matrix, value):
        cnt = 0
        for row in matrix:
            if row[-1] <= value:
                cnt += len(row)
                continue
            elif row[0] > value:
                break
            else:
                idx = 0
                while idx < len(row) and row[idx] <= value:
                    idx += 1
                cnt += idx
        return cnt