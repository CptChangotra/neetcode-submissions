# split into substrings such that a character appear in one substring only
# hashtable lets us know where to find a character and to judge the end
# size to append and display result

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIndex = {}
        for i, c in enumerate(s):
            lastIndex[c] = i

        res = []
        size = 0
        end = 0
        for i, c in enumerate(s):
            size += 1
            end = max(lastIndex[c], end)

            if i == end:
                res.append(size)
                size = 0
        
        return res