class Solution(object):
    def secondHighest(self, s):
        first = -1
        second = -1

        for ch in s:
            if ch <= '9':
                d = ord(ch) - 48
                if d > first:
                    second = first
                    first = d
                elif second < d < first:
                    second = d
                if second == 8:
                    return 8

        return second
        
        """
        :type s: str
        :rtype: int
        """
        