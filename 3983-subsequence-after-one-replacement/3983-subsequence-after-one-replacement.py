class Solution(object):
    def canMakeSubsequence(self, s, t):
        m = len(s)
        if m > len(t):
            return False

        match0 = 0
        match1 = 0

        for ch in t:
            next1 = match1 + 1 if s[match1] == ch else match1
            if match0 + 1 > next1:
                next1 = match0 + 1
            match1 = next1

            if match1 == m:
                return True

            if match0 < m and s[match0] == ch:
                match0 += 1

        return False
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        