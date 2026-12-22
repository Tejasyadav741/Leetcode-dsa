class Solution(object):
    def minDeletion(self, s, k):
        if k >= len(s):
            return 0

        freq = [0] * 26
        distinct = 0
        for ch in s:
            idx = ord(ch) - 97
            if freq[idx] == 0:
                distinct += 1
            freq[idx] += 1

        if distinct <= k:
            return 0

        freq.sort()
        return sum(freq[26 - distinct:26 - k])
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        