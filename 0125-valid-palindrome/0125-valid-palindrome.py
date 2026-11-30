class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned=""
        for letter in s:
            if ord(letter) in range(65,91) or ord(letter) in range(97,123) or ord(letter) in range(48,58):
                cleaned+=letter
        cleaned=cleaned.lower()

        reversed_string=""
        l,r=0,len(cleaned)-1
        while l<=r:
            if cleaned[l]!=cleaned[r]:
                return False
            l=l+1
            r=r-1
        return True
    