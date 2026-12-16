class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        bs = {}
        bt = {}
        if len(s) != len(t): return False
        
        for i in range(len(s)):
            if s[i] in bs:
                bs[s[i]] += 1
            else:
                bs[s[i]] = 1
            if t[i] in bt:
                bt[t[i]] += 1
            else:
                bt[t[i]] = 1
        
        return bs == bt