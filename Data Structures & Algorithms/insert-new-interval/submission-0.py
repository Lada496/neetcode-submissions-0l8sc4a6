class Solution:
    def insert(self, intervals: List[List[int]],
               newInterval: List[int]) -> List[List[int]]:
        if not intervals:
            return [newInterval]

        l, r = 0, len(intervals) - 1

        # Find the first interval whose start >= newInterval's start.
        while l < r:
            m = (l + r) // 2
            if intervals[m][0] >= newInterval[0]:
                r = m
            else:
                l = m + 1

        # If no interval satisfies the condition, insert at the end.
        if newInterval[0] > intervals[-1][0]:
            l = len(intervals)

        ans = []
        i = 0  # Position in the combined sequence.
        j = 0  # Next original interval to process.

        while i < len(intervals) + 1:
            if i == l:
                start, end = newInterval
            else:
                start, end = intervals[j]
                j += 1

            if not ans or start > ans[-1][1]:
                ans.append([start, end])
            else:
                ans[-1][1] = max(ans[-1][1], end)

            i += 1

        return ans