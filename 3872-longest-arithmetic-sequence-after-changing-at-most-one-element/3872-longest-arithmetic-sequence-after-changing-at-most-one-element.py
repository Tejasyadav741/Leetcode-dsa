class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)

        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, 0, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
        ans = right[1] + 1
        left_len = 1 

        for i in range(1, n - 1):
            if left_len + 1 > ans:
                ans = left_len + 1
            if right[i + 1] + 1 > ans:
                ans = right[i + 1] + 1

            span = nums[i + 1] - nums[i - 1]
            if (span & 1) == 0:
                diff = span // 2
                l_count = left_len if (i >= 2 and nums[i - 1] - nums[i - 2] == diff) else 1
                r_count = right[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == diff) else 1
                merged = l_count + 1 + r_count
                if merged > ans:
                    ans = merged

            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left_len += 1
            else:
                left_len = 2
        if left_len + 1 > ans:
            ans = left_len + 1

        return ans
        """
        :type nums: List[int]
        :rtype: int
        """
        