class Solution:
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:
        indexed_interval = []
        for idx, interval in enumerate(intervals):
            indexed_interval.append(interval + [idx])
        indexed_interval.sort()

        ans = [-1] * len(intervals)
        for start, end, idx_o in indexed_interval:
            idx = self.find(indexed_interval, end)
            if 0 <= idx < len(intervals):
                ans[idx_o] = indexed_interval[idx][2]
        return ans
    
    def find(self, array, target):
        left = 0
        right = len(array) - 1

        while left <= right:
            mid = left + (right - left) // 2
            midV = array[mid][0]
            if midV >= target:
                right = mid -1
            else:
                left = mid + 1
        return left