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