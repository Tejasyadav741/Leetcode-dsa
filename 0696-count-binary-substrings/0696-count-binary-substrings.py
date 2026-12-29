class Solution(object):
    def countBinarySubstrings(self, s):
        prev_char = s[0]
        prev_run = 0
        curr_run = 0
        ans = 0

        for ch in s:
            if ch == prev_char:
                curr_run += 1
            else:
                ans += prev_run if prev_run < curr_run else curr_run
                prev_run = curr_run
                curr_run = 1
                prev_char = ch

        return ans + (prev_run if prev_run < curr_run else curr_run)
        """
        :type s: str
        :rtype: int
        """
        