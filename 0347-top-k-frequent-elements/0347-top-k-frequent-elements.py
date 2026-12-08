class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freqs={}
        for i in set(nums):
            freqs[i]=nums.count(i)
        b=sorted(freqs,key=freqs.get,reverse=True)
        return b[:k]
