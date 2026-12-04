class Solution(object):
    def firstMatchingIndex(self, s):
        for i in range((len(s) + 1) // 2):
            if s[i] == s[~i]:
                return i
        return -1
        """
        :type s: str
        :rtype: int
        """
        