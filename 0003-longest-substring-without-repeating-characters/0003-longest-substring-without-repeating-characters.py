class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans=0
        lastseen={}
        left,right=0,0
        while right<len(s):
            if s[right] in lastseen:
                left=max(left,lastseen[s[right]]+1)

            lastseen[s[right]]=right
            currentLength=right-left+1
            ans=max(ans,currentLength)
            right+=1
        return ans

