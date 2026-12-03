class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left=1
        right=max(piles)
        min_value=float('inf')
        while left<=right:
            Sum=0
            mid=(left+right)//2
            for i in piles:
                Sum+=(i+mid-1)//mid
            if Sum<=h:
                min_value=min(min_value,mid)
                right=mid-1
            else:
                left=mid+1
        return min_value
            