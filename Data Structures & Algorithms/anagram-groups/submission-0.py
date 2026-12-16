class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # calculate how frequent a char appears in a word
        # curate them all under a dictionary
        # create an alphabet map and use it as a hash bucket
        # print then hashmap

        buckets = {}

        for str in strs:
            alphas = [0] * 26
            for char in str:
                alphas[ord(char) - ord('a')] += 1
            currKey = tuple(alphas)
            if currKey not in buckets:
                buckets[currKey] = []
            buckets[currKey].append(str)
        
        return list(buckets.values())