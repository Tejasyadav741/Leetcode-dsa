class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        if not pairs:
            return s

        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]] 
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                if size[ra] < size[rb]:
                    ra, rb = rb, ra
                parent[rb] = ra
                size[ra] += size[rb]

        groups = {}
        for i in range(n):
            r = find(i)
            if size[r] > 1:
                if r in groups:
                    groups[r].append(i)
                else:
                    groups[r] = [i]

        res = list(s)
        for indices in groups.values():
            chars = sorted(res[i] for i in indices)
            for k, idx in enumerate(indices):
                res[idx] = chars[k]

        return "".join(res)
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        