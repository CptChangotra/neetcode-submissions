class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # create a variable sliding window
        # check for the character windowFrequencies and update them accordingly
        # len(window) - max freq = char(s) to change <= k -> okay! good!
        # else corrupt window: move l + 1 and reduce its windowFrequency in the window

        windowFreq = {}
        l = 0
        longest = 0

        for r in range(len(s)):
            # if already in window, increase its frequency, else set it to 1
            windowFreq[s[r]] = 1 + windowFreq.get(s[r], 0)

            windowSize = r - l + 1
            wordsToChange = windowSize - max(windowFreq.values())

            # more words to change than allowed -> corrupt window
            # find a new window that we can afford
            if wordsToChange > k:
                windowFreq[s[l]] -= 1
                l += 1

            longest = max(longest, r - l + 1)
                
        return longest