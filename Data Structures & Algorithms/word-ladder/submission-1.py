from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: return 0

        nei = collections.defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for j in range(len(word)):
                # till [j - 1] + "+" + [j + n]
                pattern = word[:j] + "*" + word[j + 1:]
                nei[pattern].append(word)
        
        visit = set([beginWord])
        q = deque([beginWord])
        res = 1
        while q:
            # rounds counter
            for _ in range(len(q)):
                word = q.popleft()
                # we found our word! loop end trigger
                if word == endWord: return res
                # find the word
                for j in range(len(word)):
                    # find the bucket
                    pattern = word[:j] + "*" + word[j + 1:]
                    # search from the bucket
                    for neiWord in nei[pattern]:
                        if neiWord not in visit:
                            visit.add(neiWord)
                            q.append(neiWord)
            res += 1
        
        # didn't find it, so return 0
        return 0