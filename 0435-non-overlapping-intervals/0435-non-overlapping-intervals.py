class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        res=[]
        intervals.sort()
        for curr in intervals:
            if not res or curr[0]>=res[-1][1]:
                res.append(curr)
            else:
                if curr[1]<res[-1][1]:
                    res[-1]=curr
        return len(intervals)-len(res)