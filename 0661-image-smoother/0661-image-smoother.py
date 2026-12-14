class Solution(object):
    def imageSmoother(self, img):
        m = len(img)
        n = len(img[0])

        for r in range(m):
            r0 = 0 if r == 0 else r - 1
            r1 = m - 1 if r == m - 1 else r + 1
            for c in range(n):
                c0 = 0 if c == 0 else c - 1
                c1 = n - 1 if c == n - 1 else c + 1

                total = 0
                for nr in range(r0, r1 + 1):
                    row = img[nr]
                    for nc in range(c0, c1 + 1):
                        total += row[nc] & 255

                count = (r1 - r0 + 1) * (c1 - c0 + 1)
                img[r][c] |= (total // count) << 8

        for r in range(m):
            row = img[r]
            for c in range(n):
                row[c] >>= 8

        return img
        """
        :type img: List[List[int]]
        :rtype: List[List[int]]
        """
        