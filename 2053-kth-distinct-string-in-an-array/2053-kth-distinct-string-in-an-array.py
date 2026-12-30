class Solution(object):
    def kthDistinct(self, arr, k):
        is_distinct = {}
        for s in arr:
            is_distinct[s] = s not in is_distinct

        for s in arr:
            if is_distinct[s]:
                k -= 1
                if k == 0:
                    return s

        return ""
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        