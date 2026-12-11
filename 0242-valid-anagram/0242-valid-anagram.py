from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        a={}
        b={}
        for ch in s:
            a[ch]=a.get(ch,0)+1
        for ch in t:
            b[ch]=b.get(ch,0)+1
        for key,value in a.items():
            if b.get(key,0)!=value:
                return False
        return True
