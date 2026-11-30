class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        m = len(flowerbed)
        i = 0
        while i < m and n > 0:
            if flowerbed[i] == 1:
                i += 2
            elif i == m - 1 or flowerbed[i + 1] == 0:
                n -= 1
                i += 2
            else:
                i += 3
        return n == 0
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        