class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freqs={}
        for i in nums:
            freqs[i]=freqs.get(i,0)+1
        b=sorted(freqs,key=freqs.get,reverse=True)
        return b[:k]
