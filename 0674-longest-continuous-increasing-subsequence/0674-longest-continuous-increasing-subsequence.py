class Solution(object):
    def findLengthOfLCIS(self, nums):
        max_len = 1
        curr_len = 1
        prev = nums[0]

        for num in nums:
            if num > prev:
                curr_len += 1
            else:
                if curr_len > max_len:
                    max_len = curr_len
                curr_len = 1
            prev = num

        return curr_len if curr_len > max_len else max_len
        """
        :type nums: List[int]
        :rtype: int
        """
        