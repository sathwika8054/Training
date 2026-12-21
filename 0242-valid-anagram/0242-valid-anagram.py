from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''m=len(s)
        n=len(t)
        if m!=n:
            return False
        for i in t:
            if s.count(i)==t.count(i):
                return True 
        return False'''
        if len(s)!=len(t):
            return False
        s_=dict()
        t_=dict()
        for ch in s:
            if ch in s_:
                s_[ch]+=1
            else:
                s_[ch]=1
        for ch in t:
            if ch in t_:
                t_[ch]+=1
            else:
                t_[ch]=1
        for key,value in s_.items():
            if t_.get(key)!=value:
                return False
        return True
