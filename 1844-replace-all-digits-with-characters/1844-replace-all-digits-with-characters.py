class Solution(object):
    def replaceDigits(self, s):
        res = list(s)

        for i in range(1, len(res), 2):
            res[i] = chr(ord(res[i - 1]) + ord(res[i]) - 48)

        return "".join(res)
        """
        :type s: str
        :rtype: str
        """
        