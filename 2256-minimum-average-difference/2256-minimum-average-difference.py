class Solution(object):
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        min_diff = float('inf')
        best_idx = 0

        for i, val in enumerate(nums):
            prefix_sum += val
            left_avg = prefix_sum // (i + 1)
            right_count = n - i - 1
            right_avg = (total_sum - prefix_sum) // right_count if right_count else 0

            diff = abs(left_avg - right_avg)
            if diff == 0:
                return i
            if diff < min_diff:
                min_diff = diff
                best_idx = i

        return best_idx
        """
        :type nums: List[int]
        :rtype: int
        """
        