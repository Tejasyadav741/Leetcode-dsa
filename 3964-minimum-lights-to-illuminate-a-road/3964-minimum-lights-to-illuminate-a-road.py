class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        left_reach = n
        for i in range(n - 1, -1, -1):
            v = lights[i]
            if v > 0 and i - v < left_reach:
                left_reach = i - v
            if left_reach <= i:
                lights[i] = ~v
        right_reach = -1
        extra = 0
        for i in range(n):
            raw = lights[i]
            if raw < 0:
                lit_from_right = True
                v = ~raw
                lights[i] = v
            else:
                lit_from_right = False
                v = raw

            if v > 0 and i + v > right_reach:
                right_reach = i + v

            if not lit_from_right and right_reach < i:
                extra += 1
                right_reach = i + 2

        return extra
        """
        :type lights: List[int]
        :rtype: int
        """
        