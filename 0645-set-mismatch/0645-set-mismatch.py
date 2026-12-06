class Solution(object):
    def findErrorNums(self, nums):
        n = len(nums)
        diff = 0
        sq_diff = 0

        for i in range(n):
            v = nums[i]
            expected = i + 1
            diff += v - expected
            sq_diff += v * v - expected * expected

        sum_dm = sq_diff // diff
        dup = (diff + sum_dm) // 2
        missing = dup - diff

        return [dup, missing]
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        