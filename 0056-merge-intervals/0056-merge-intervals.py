class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        result=[]
        if intervals is None:
            return result
        else:
            intervals.sort()
            prev=intervals[0]
            for i in range(1,len(intervals)):
                curr=intervals[i]
                if curr[0]<=prev[1]:
                    prev=[prev[0],max(curr[1],prev[1])]
                else:
                    result.append(prev)
                    prev=curr
            result.append(prev)
            return result
         
