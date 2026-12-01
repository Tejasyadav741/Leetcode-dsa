class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return (x // gcd(x, y)) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        left = 1
        right = min(2000000000, n * min(a, b, c))

        while left < right:
            mid = (left + right) >> 1
            count = (mid // a) + (mid // b) + (mid // c) \
                    - (mid // ab) - (mid // bc) - (mid // ac) \
                    + (mid // abc)

            if count < n:
                left = mid + 1
            else:
                right = mid

        return left
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        