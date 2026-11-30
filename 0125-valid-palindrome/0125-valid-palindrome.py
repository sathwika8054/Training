class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean=""
        for ch in s:
            if ord(ch) in range(65,91) or ord(ch) in range(97,123) or ord(ch) in range(48,58):
                clean+=ch.lower()
        l=0
        r=len(clean)-1
        while l<r:
            if clean[l]!=clean[r]:
                return False
            else:
                r-=1
                l+=1
        return True