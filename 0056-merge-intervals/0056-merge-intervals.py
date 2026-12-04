class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        result=[]
        for curr in intervals:
            if not result or result[-1][1]<curr[0]:
                result.append(curr)
            else:
                result[-1][1]=max(result[-1][1],curr[1])
        return result

        