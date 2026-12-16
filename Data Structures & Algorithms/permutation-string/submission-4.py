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

        # check the first window for premature success
        if freqS1 == freqS2:
            return True
        else:
            # move the len(s1) window around s2
            for i in range(len(s1), len(s2)):
                # window now back as before
                l, r = s2[i - len(s1)], s2[i]
                # we are now moving the window to the right with
                # fixed size
                # removed the olderLeft from map
                freqS2[l] -= 1
                if freqS2[l] == 0:
                    del freqS2[l]
                # added newerRight to the map
                freqS2[s2[i]] = 1 + freqS2.get(s2[i], 0)
                if freqS1 == freqS2:
                    subsetExists = True
                    break;
        
        
        return subsetExists

        # HOW THE INDEXING WORKS
        # Pehle r step ahead krega
        # Dekhega L chor nhi rha clingy h, pr agge bddne ko l ko chorne pdega
        # l ko chor hi diya, phir r ke new friend ki jgah bni
        
        # s1 = "vaasu"
        # s2 = "hahavaasuhuhuchangotra"

        # len(s1) = 5
        # len(s2) = 22

        # Before map update. Pointers at size + 1 apart
        # l is clingy, we need to break him up from map
        # r is new and shiny! add him in the map!

        # hahavaasuhuhuchangotra
        # ______
        # ^    ^
        # 0   len(s1) - 0 

        # After map update. pointers at size apart
        # hahavaasuhuhuchangotra
        #  _____
        #  ^   ^ 
        # 0   len(s1) - 0 

