class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # s2 contains a subset of s1 -> true
        # in s2, use a window = len(s1) to check for same freq as s1
        if len(s1) > len(s2):
            return False

        # build a frequency map for s1
        freqS1 = {}
        subsetExists = False
        for s in s1:
            freqS1[s] = 1 + freqS1.get(s, 0)
        
        # initialize the window with len(s1)
        freqS2 = {}
        for i in range(len(s1)):
            freqS2[s2[i]] = 1 + freqS2.get(s2[i], 0)

        if freqS1 == freqS2:
            return True
        else:
            # move the len(s1) window around s2
            for i in range(len(s1), len(s2)):
                l, r = s2[i - len(s1)], s2[i]
                freqS2[l] -= 1
                if freqS2[l] == 0:
                    del freqS2[l]
                freqS2[s2[i]] = 1 + freqS2.get(s2[i], 0)
                if freqS1 == freqS2:
                    subsetExists = True
                    break;
        
        
        return subsetExists