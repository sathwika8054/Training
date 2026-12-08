class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freqs={}
        for i in nums:
            if i in freqs:
                freqs[i]+=1
            else:
                freqs[i]=1
        
        b=sorted(freqs,key=freqs.get,reverse=True)
        return b[:k]
