class Solution(object):
    def isPrefixString(self, s, words):
        n = len(s)
        idx = 0

        for word in words:
            if not s.startswith(word, idx):
                return False
            idx += len(word)
            if idx == n:
                return True

        return False
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        