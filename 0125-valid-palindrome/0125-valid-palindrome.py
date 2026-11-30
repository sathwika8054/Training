class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned=""
        for letter in s:
            if ord(letter) in range(65,91) or ord(letter) in range(97,123) or ord(letter) in range(48,58):
                cleaned+=letter
        cleaned=cleaned.lower()

        return cleaned==cleaned[::-1]
    