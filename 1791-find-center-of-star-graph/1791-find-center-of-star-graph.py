class Solution(object):
    def findCenter(self, edges):
        u, v = edges[0]
        e1 = edges[1]
        if u == e1[0] or u == e1[1]:
            return u
        return v
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        