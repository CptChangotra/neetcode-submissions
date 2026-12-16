class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # implement a set so that we could check for duplicates
        # variable sliding window
        # eliminate dupicates by shifting the left side to right
        charSet = set()

        l = 0
        maxSS = 0

        for r in s:
            while r in charSet:
                # the window has a duplicate, corrupt window
                charSet.remove(s[l])
                l += 1
                # now discard the window and start a new window
                # from the point of no duplicates
            charSet.add(r)
            maxSS = max(maxSS, len(charSet))

        return maxSS

        # a b c a d e f
        # _ _ _ _
        #       ^ duplicate: window corrupt
        # set = (a, b, c)
    
        # a b c a d e f
        #   _ _ _ _ _ _ end of program: longest recorded: 6
        # set = (a, b, c, d, e, f)

        # z x y z x z y
        # _ _ _ _
        #       ^ duplicate: window corrupt

        # z x y z x z y
        #   _ _ _ _
        #         ^ duplicate: window corrupt

        # z x y z x z y
        #     _ _ _ _
        #           ^ duplicate. window corrupt

        # z x y z x z y
        #       _ _ _ _
        #           ^ duplicate

        # z x y z x z y
        #         _ _ _ end of program: longest recorded: 3