class Solution(object):
    def findRestaurant(self, list1, list2):
        if len(list1) > len(list2):
            list1, list2 = list2, list1
        index_map = {s: i for i, s in enumerate(list1)}
        min_sum = float('inf')
        res = []
        for j, s in enumerate(list2):
            if j > min_sum:
                break
            i = index_map.get(s)
            if i is not None:
                total = i + j
                if total < min_sum:
                    min_sum = total
                    res = [s]
                elif total == min_sum:
                    res.append(s)
        return res
        """
        :type list1: List[str]
        :type list2: List[str]
        :rtype: List[str]
        """
        